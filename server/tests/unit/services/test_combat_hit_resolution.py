"""Opposed-roll resolution for melee swings (#992)."""

import uuid
from types import SimpleNamespace
from typing import cast
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from server.game.skill_service import SuccessLevel
from server.models.combat import CombatInstance, CombatParticipant, CombatParticipantType
from server.services.combat_hit_resolution import (
    HitOutcome,
    hit_rolls_apply,
    resolve_exchange,
    resolve_opposed,
    resolve_stopped_swing,
)
from server.services.combat_service import CombatService
from server.services.combat_turn_participant_actions import player_weapon_skill

E, H, R, F, X = (
    SuccessLevel.EXTREME,
    SuccessLevel.HARD,
    SuccessLevel.REGULAR,
    SuccessLevel.FAILURE,
    SuccessLevel.FUMBLE,
)


@pytest.mark.parametrize(
    ("attack", "defense", "fight_back", "expected"),
    [
        (F, E, False, HitOutcome.MISS),
        (X, F, True, HitOutcome.MISS),
        (R, F, False, HitOutcome.HIT),
        (R, X, True, HitOutcome.HIT),
        (R, None, False, HitOutcome.HIT),
        (R, R, False, HitOutcome.DODGED),  # tie: a dodge wins
        (R, R, True, HitOutcome.HIT),  # tie: the attacker beats a fight back
        (R, H, False, HitOutcome.DODGED),
        (R, H, True, HitOutcome.FOUGHT_BACK),
        (E, H, False, HitOutcome.HIT),
        (H, E, True, HitOutcome.FOUGHT_BACK),
    ],
)
def test_resolve_opposed(
    attack: SuccessLevel, defense: SuccessLevel | None, fight_back: bool, expected: HitOutcome
) -> None:
    assert resolve_opposed(attack, defense, fight_back) is expected


# --- resolve_exchange / resolve_stopped_swing ---

_MOD = "server.services.combat_hit_resolution"


def _participant(kind: CombatParticipantType, name: str, **extra: object) -> CombatParticipant:
    participant = CombatParticipant(
        participant_id=uuid.uuid4(), participant_type=kind, name=name, current_dp=20, max_dp=20, dexterity=60
    )
    for key, value in extra.items():
        setattr(participant, key, value)
    return participant


def _pc() -> CombatParticipant:
    return _participant(CombatParticipantType.PLAYER, "Armitage")


def _npc(**base_stats: object) -> CombatParticipant:
    return _participant(CombatParticipantType.NPC, "Ghoul", npc_base_stats=dict(base_stats))


class _Service:
    """The parts of CombatService hit resolution touches."""

    def __init__(self) -> None:
        self.roll: AsyncMock = AsyncMock(return_value=SuccessLevel.EXTREME)
        self.apply: AsyncMock = AsyncMock(return_value=(False, False, None))
        self.finalize: AsyncMock = AsyncMock(return_value=SimpleNamespace(combat_ended=True))
        self.complete: AsyncMock = AsyncMock()
        self.skill_service: SimpleNamespace | None = SimpleNamespace(roll_skill_by_key=self.roll)
        self.apply_damage_and_check_involuntary_flee: AsyncMock = self.apply
        self.finalize_attack_result: AsyncMock = self.finalize
        self.handle_combat_completion: AsyncMock = self.complete

    def get_npc_combat_integration_service(self) -> None:
        return None

    @property
    def combat(self) -> CombatService:
        return cast(CombatService, cast(object, self))


def _rolled_key(service: _Service) -> str:
    assert service.roll.await_args is not None
    return cast(str, service.roll.await_args.args[1])


def _call_args(mock: AsyncMock) -> tuple[object, ...]:
    assert mock.await_args is not None
    return cast(tuple[object, ...], mock.await_args.args)


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("flags", "key", "expected"), [(0, "dodge", HitOutcome.DODGED), (1, "fighting", HitOutcome.FOUGHT_BACK)]
)
async def test_a_player_dodges_unless_auto_fight_back_is_on(flags: int, key: str, expected: HitOutcome) -> None:
    service = _Service()
    with (
        patch(f"{_MOD}._load_player", AsyncMock(return_value=SimpleNamespace(player_flags=flags))),
        patch(f"{_MOD}.random.randint", return_value=40),  # the NPC: a Regular success at 50
    ):
        outcome = await resolve_exchange(service.combat, _npc(), _pc())
    assert outcome is expected
    assert _rolled_key(service) == key


@pytest.mark.asyncio
async def test_a_firearm_can_only_be_dodged() -> None:
    service = _Service()
    shooter = _npc(attacks=[{"skill": "firearms_handgun", "skill_pct": 50}])
    with (
        patch(f"{_MOD}._load_player", AsyncMock(return_value=SimpleNamespace(player_flags=1))),
        patch(f"{_MOD}.random.randint", return_value=40),
    ):
        assert await resolve_exchange(service.combat, shooter, _pc()) is HitOutcome.DODGED
    assert _rolled_key(service) == "dodge"


@pytest.mark.asyncio
async def test_an_npc_without_dexterity_never_dodges() -> None:
    service = _Service()
    defender = _npc(attacks=[{"skill_pct": 0}])
    with (
        patch("server.services.combat_turn_participant_actions.player_weapon_skill", return_value="fighting"),
        patch(f"{_MOD}._load_player", AsyncMock(return_value=None)),
        patch(f"{_MOD}.random.randint", return_value=2),
    ):
        assert await resolve_exchange(service.combat, _pc(), defender) is HitOutcome.HIT


def _fight(attacker: CombatParticipant, defender: CombatParticipant) -> CombatInstance:
    return CombatInstance(participants={attacker.participant_id: attacker, defender.participant_id: defender})


@pytest.mark.asyncio
async def test_a_dodge_earns_the_player_defence_threat_and_deals_nothing() -> None:
    service, npc, player = _Service(), _npc(), _pc()
    combat = _fight(npc, player)

    result = await resolve_stopped_swing(service.combat, combat, npc, player, HitOutcome.DODGED)

    assert (result.success, result.damage) == (True, 0)
    assert combat.npc_hate_lists[npc.participant_id][player.participant_id] == 5.0
    service.apply.assert_not_awaited()
    service.complete.assert_awaited_once()


@pytest.mark.asyncio
async def test_a_miss_earns_no_threat() -> None:
    service, npc, player = _Service(), _npc(), _pc()
    combat = _fight(npc, player)
    _ = await resolve_stopped_swing(service.combat, combat, npc, player, HitOutcome.MISS)
    assert combat.npc_hate_lists == {}


@pytest.mark.asyncio
async def test_an_npc_counter_on_a_player_is_capped_at_one() -> None:
    service, player, npc = _Service(), _pc(), _npc(attacks=[{"min_damage": 9, "max_damage": 9}])
    result = await resolve_stopped_swing(service.combat, _fight(player, npc), player, npc, HitOutcome.FOUGHT_BACK)
    assert _call_args(service.apply)[3] == 1
    assert result.combat_ended and not result.target_died


@pytest.mark.asyncio
async def test_a_player_counter_deals_full_damage() -> None:
    service, npc, player = _Service(), _npc(), _pc()
    with patch(
        "server.services.combat_turn_participant_actions.resolve_player_attack_damage",
        AsyncMock(return_value=(14, "physical")),
    ):
        _ = await resolve_stopped_swing(service.combat, _fight(npc, player), npc, player, HitOutcome.FOUGHT_BACK)
    assert _call_args(service.finalize)[1:4] == (player, npc, 14)


def test_rolls_are_skipped_for_phantoms_and_without_a_skill_Service() -> None:
    service = _Service()
    phantom = _participant(CombatParticipantType.PHANTOM, "Shade")
    assert hit_rolls_apply(service.combat, _npc(), _pc())
    assert not hit_rolls_apply(service.combat, phantom, _pc())
    service.skill_service = None
    assert not hit_rolls_apply(service.combat, _npc(), _pc())


@pytest.mark.parametrize(("skill_key", "expected"), [("firearms_handgun", "firearms"), ("fighting_axe", "fighting")])
def test_a_players_weapon_picks_the_attack_skill(skill_key: str, expected: str) -> None:
    player = SimpleNamespace(get_equipped_items=lambda: {"main_hand": {"prototype_id": "x"}})
    weapon = SimpleNamespace(skill_key=skill_key)
    module = "server.services.combat_turn_participant_actions"
    with (
        patch(f"{module}.get_combat_container_services", return_value=(None, MagicMock(), None)),
        patch(f"{module}.resolve_weapon_attack_from_equipped", return_value=weapon),
    ):
        assert player_weapon_skill(player, MagicMock()) == expected
