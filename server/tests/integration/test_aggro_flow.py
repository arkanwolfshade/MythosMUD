"""
Integration tests for aggro/threat flow (ADR-016).

Scenarios: healer overpull, tank swap, taunt from next room, stealth wipe.
Uses real CombatInstance and aggro_threat module; no full combat service or NATS.
"""

import uuid
from unittest.mock import AsyncMock, MagicMock

import pytest

from server.models.combat import CombatInstance, CombatParticipant, CombatParticipantType
from server.services import aggro_threat, combat_protect_action
from server.services.combat_hit_resolution import HitOutcome, resolve_stopped_swing


def _make_combat(room_id: str = "room_1") -> CombatInstance:
    return CombatInstance(combat_id=uuid.uuid4(), room_id=room_id, participants={})


def _make_participant(
    name: str,
    participant_type: CombatParticipantType = CombatParticipantType.PLAYER,
    current_dp: int = 50,
    npc_type: str | None = None,
    aggression_level: int | None = None,
) -> CombatParticipant:
    return CombatParticipant(
        participant_id=uuid.uuid4(),
        participant_type=participant_type,
        name=name,
        current_dp=current_dp,
        max_dp=100,
        dexterity=10,
        npc_type=npc_type,
        aggression_level=aggression_level,
    )


def test_aggro_healer_overpull_switches_target() -> None:
    """Tank has threat; healer does one big heal; after UpdateAggro mob switches to healer."""
    combat = _make_combat()
    npc = _make_participant("Mob", CombatParticipantType.NPC)
    tank = _make_participant("Tank", CombatParticipantType.PLAYER)
    healer = _make_participant("Healer", CombatParticipantType.PLAYER)
    combat.participants[npc.participant_id] = npc
    combat.participants[tank.participant_id] = tank
    combat.participants[healer.participant_id] = healer

    aggro_threat.add_damage_threat(combat, npc.participant_id, tank.participant_id, 100.0)
    combat.npc_current_target[npc.participant_id] = tank.participant_id

    # Healer heals for enough to exceed 110% of tank (100): need >= 110 threat from heal
    # heal_amount * 0.5 >= 110 -> heal_amount >= 220
    aggro_threat.add_heal_threat(combat, npc.participant_id, healer.participant_id, 220.0, factor=0.5)

    target_id, did_switch = aggro_threat.update_aggro(combat, npc, "room_1", combat.participants, stability_margin=0.10)

    assert target_id == healer.participant_id
    assert did_switch is True
    assert combat.npc_current_target[npc.participant_id] == healer.participant_id


def test_aggro_tank_swap_taunt_sequence() -> None:
    """Tank A taunts (room-local), gets top. Tank B taunts, gets top. Mob switches to B."""
    combat = _make_combat()
    npc = _make_participant("Mob", CombatParticipantType.NPC)
    tank_a = _make_participant("TankA", CombatParticipantType.PLAYER)
    tank_b = _make_participant("TankB", CombatParticipantType.PLAYER)
    combat.participants[npc.participant_id] = npc
    combat.participants[tank_a.participant_id] = tank_a
    combat.participants[tank_b.participant_id] = tank_b

    # Tank A taunts (same room) -> becomes top
    applied_a = aggro_threat.apply_taunt(combat, npc.participant_id, tank_a.participant_id, "room_1", "room_1")
    assert applied_a is True
    target_id, _ = aggro_threat.update_aggro(combat, npc, "room_1", combat.participants, stability_margin=0.10)
    assert target_id == tank_a.participant_id

    # Tank B taunts (same room) -> becomes top
    applied_b = aggro_threat.apply_taunt(combat, npc.participant_id, tank_b.participant_id, "room_1", "room_1")
    assert applied_b is True
    target_id, did_switch = aggro_threat.update_aggro(combat, npc, "room_1", combat.participants, stability_margin=0.10)
    assert target_id == tank_b.participant_id
    assert did_switch is True
    assert combat.npc_current_target[npc.participant_id] == tank_b.participant_id


def test_aggro_taunt_from_next_room_no_effect() -> None:
    """Taunt from adjacent room has no effect; mob does not switch."""
    combat = _make_combat("room_1")
    npc = _make_participant("Mob", CombatParticipantType.NPC)
    tank = _make_participant("Tank", CombatParticipantType.PLAYER)
    taunter_other_room = _make_participant("Taunter", CombatParticipantType.PLAYER)
    combat.participants[npc.participant_id] = npc
    combat.participants[tank.participant_id] = tank
    combat.participants[taunter_other_room.participant_id] = taunter_other_room

    aggro_threat.get_or_create_hate_list(combat, npc.participant_id)[tank.participant_id] = 100.0
    combat.npc_current_target[npc.participant_id] = tank.participant_id

    # Taunt from room_2 (combat is in room_1) -> no-op
    applied = aggro_threat.apply_taunt(
        combat,
        npc.participant_id,
        taunter_other_room.participant_id,
        "room_1",
        "room_2",
    )
    assert applied is False

    target_id, did_switch = aggro_threat.update_aggro(combat, npc, "room_1", combat.participants, stability_margin=0.10)
    assert target_id == tank.participant_id
    assert did_switch is False


def test_aggro_stealth_wipe_switches_to_next() -> None:
    """Player in combat enters stealth; that player removed from NPC hate list; mob switches to next."""
    combat = _make_combat()
    npc = _make_participant("Mob", CombatParticipantType.NPC)
    player_a = _make_participant("PlayerA", CombatParticipantType.PLAYER)
    player_b = _make_participant("PlayerB", CombatParticipantType.PLAYER)
    combat.participants[npc.participant_id] = npc
    combat.participants[player_a.participant_id] = player_a
    combat.participants[player_b.participant_id] = player_b

    hate = aggro_threat.get_or_create_hate_list(combat, npc.participant_id)
    hate[player_a.participant_id] = 200.0
    hate[player_b.participant_id] = 100.0
    combat.npc_current_target[npc.participant_id] = player_a.participant_id

    aggro_threat.on_player_entered_stealth(combat, player_a.participant_id)

    assert player_a.participant_id not in hate or hate.get(player_a.participant_id, 0) == 0
    assert hate.get(player_b.participant_id) == 100.0

    target_id, did_switch = aggro_threat.update_aggro(combat, npc, "room_1", combat.participants, stability_margin=0.10)
    assert target_id == player_b.participant_id
    assert did_switch is True


def test_aggro_passive_mob_no_damage_threat_taunt_switches() -> None:
    """passive_mob: attack adds no threat; taunt adds threat and UpdateAggro switches to taunter."""
    combat = _make_combat()
    npc = _make_participant("PassiveMob", CombatParticipantType.NPC, npc_type="passive_mob")
    player = _make_participant("Player", CombatParticipantType.PLAYER)
    taunter = _make_participant("Taunter", CombatParticipantType.PLAYER)
    combat.participants[npc.participant_id] = npc
    combat.participants[player.participant_id] = player
    combat.participants[taunter.participant_id] = taunter

    # Player attacks passive mob -> no damage threat (passive_mob ignores damage)
    aggro_threat.add_damage_threat(combat, npc.participant_id, player.participant_id, 100.0, npc_participant=npc)
    assert npc.participant_id not in combat.npc_hate_lists or combat.npc_hate_lists[npc.participant_id] == {}

    # Taunter taunts (same room) -> gets threat above zero
    applied = aggro_threat.apply_taunt(combat, npc.participant_id, taunter.participant_id, "room_1", "room_1")
    assert applied is True
    target_id, did_switch = aggro_threat.update_aggro(combat, npc, "room_1", combat.participants, stability_margin=0.10)
    assert target_id == taunter.participant_id
    assert did_switch is True
    assert combat.npc_current_target[npc.participant_id] == taunter.participant_id


def test_aggro_nightgaunt_like_damage_and_heal_threat() -> None:
    """Nightgaunt-style aggressive mob: scaled damage/heal threat and UpdateAggro target selection."""
    combat = _make_combat()
    nightgaunt = _make_participant(
        "Nightgaunt",
        CombatParticipantType.NPC,
        npc_type="aggressive_mob",
        aggression_level=9,
    )
    primary = _make_participant("Primary", CombatParticipantType.PLAYER)
    secondary = _make_participant("Secondary", CombatParticipantType.PLAYER)
    combat.participants[nightgaunt.participant_id] = nightgaunt
    combat.participants[primary.participant_id] = primary
    combat.participants[secondary.participant_id] = secondary

    # Primary attacks first: with aggression_level 9 (scale 0.5 + 0.05*9 = 0.95) threat ~= 95 from 100 damage
    aggro_threat.add_damage_threat(
        combat,
        nightgaunt.participant_id,
        primary.participant_id,
        100.0,
        npc_participant=nightgaunt,
    )
    target_id, did_switch = aggro_threat.update_aggro(
        combat,
        nightgaunt,
        "room_1",
        combat.participants,
        stability_margin=0.10,
    )
    assert target_id == primary.participant_id
    assert did_switch is True
    assert combat.npc_current_target[nightgaunt.participant_id] == primary.participant_id

    # Secondary heals for enough to overtake primary when scaled by the same aggression_level factor.
    # Base heal threat factor defaults to 0.5; effective factor ~= 0.5 * 0.95 = 0.475.
    # To exceed primary's ~95 threat, we need heal_amount * 0.475 > 95 -> heal_amount > 200.
    aggro_threat.add_heal_threat(
        combat,
        nightgaunt.participant_id,
        secondary.participant_id,
        220.0,
        npc_participant=nightgaunt,
    )
    target_id, did_switch = aggro_threat.update_aggro(
        combat,
        nightgaunt,
        "room_1",
        combat.participants,
        stability_margin=0.10,
    )
    assert target_id == secondary.participant_id
    assert did_switch is True
    assert combat.npc_current_target[nightgaunt.participant_id] == secondary.participant_id


def test_aggro_support_pulls_with_utility_threat_and_no_damage() -> None:
    """#833: the tank holds the mob; a support caster applies debuffs (no damage) until the mob turns on them."""
    combat = _make_combat()
    npc = _make_participant("Mob", CombatParticipantType.NPC)
    tank = _make_participant("Tank", CombatParticipantType.PLAYER)
    support = _make_participant("Support", CombatParticipantType.PLAYER)
    for p in (npc, tank, support):
        combat.participants[p.participant_id] = p

    aggro_threat.add_damage_threat(combat, npc.participant_id, tank.participant_id, 10.0)  # tank: 10 threat
    combat.npc_current_target[npc.participant_id] = tank.participant_id

    # Two debuffs = 10 threat: level with the tank, short of the 10% margin needed to take the mob.
    for _ in range(2):
        aggro_threat.add_utility_threat(combat, npc.participant_id, support.participant_id, 5.0, npc_participant=npc)
    target_id, did_switch = aggro_threat.update_aggro(combat, npc, "room_1", combat.participants, stability_margin=0.10)
    assert did_switch is False
    assert target_id == tank.participant_id

    # A third debuff (15 >= 11) crosses it, and the support caster never dealt a point of damage.
    aggro_threat.add_utility_threat(combat, npc.participant_id, support.participant_id, 5.0, npc_participant=npc)
    target_id, did_switch = aggro_threat.update_aggro(combat, npc, "room_1", combat.participants, stability_margin=0.10)
    assert did_switch is True
    assert target_id == support.participant_id
    assert support.current_dp == 50


@pytest.mark.asyncio
async def test_aggro_protect_lets_a_tank_out_earn_the_healer_without_a_taunt() -> None:
    """#991: a healer holds the mob; the tank covers them, soaks two blows, and the mob turns on the tank."""
    combat = _make_combat()
    npc = _make_participant("Mob", CombatParticipantType.NPC)
    tank = _make_participant("Tank", CombatParticipantType.PLAYER)
    healer = _make_participant("Healer", CombatParticipantType.PLAYER)
    for p in (npc, tank, healer):
        combat.participants[p.participant_id] = p
    hate = aggro_threat.get_or_create_hate_list(combat, npc.participant_id)
    hate[healer.participant_id] = 50.0
    hate[tank.participant_id] = 10.0
    combat.npc_current_target[npc.participant_id] = healer.participant_id
    combat.set_guard(healer.participant_id, tank.participant_id, expires_round=combat.combat_round + 1)
    service = MagicMock()
    service.get_npc_combat_integration_service = MagicMock(return_value=None)

    for _ in range(2):  # two 20-damage blows the mob aims at the healer
        landed = await combat_protect_action.intercept_for_guard(service, combat, npc, healer, 20)
        assert landed is tank
    # Each absorbed blow earns 20 * 1.5 (guarding) = 30: the tank is at 70, past the healer's 50 + 10% margin.
    assert hate[tank.participant_id] == pytest.approx(70.0)
    target_id, did_switch = aggro_threat.update_aggro(combat, npc, "room_1", combat.participants, stability_margin=0.10)
    assert did_switch is True
    assert target_id == tank.participant_id


@pytest.mark.asyncio
async def test_aggro_without_protect_the_same_blows_change_nothing() -> None:
    """#991 control: with no cover the blows land on the healer and the tank's threat does not move."""
    combat = _make_combat()
    npc = _make_participant("Mob", CombatParticipantType.NPC)
    tank = _make_participant("Tank", CombatParticipantType.PLAYER)
    healer = _make_participant("Healer", CombatParticipantType.PLAYER)
    for p in (npc, tank, healer):
        combat.participants[p.participant_id] = p
    hate = aggro_threat.get_or_create_hate_list(combat, npc.participant_id)
    hate[healer.participant_id] = 50.0
    hate[tank.participant_id] = 10.0
    combat.npc_current_target[npc.participant_id] = healer.participant_id
    service = MagicMock()

    for _ in range(2):
        landed = await combat_protect_action.intercept_for_guard(service, combat, npc, healer, 20)
        assert landed is healer
    assert hate[tank.participant_id] == 10.0
    target_id, did_switch = aggro_threat.update_aggro(combat, npc, "room_1", combat.participants, stability_margin=0.10)
    assert did_switch is False
    assert target_id == healer.participant_id


@pytest.mark.asyncio
async def test_a_won_defence_lets_a_player_take_the_npcs_attention() -> None:
    """#992: dodging the NPC adds flat threat, enough here to overtake a slightly ahead ally."""
    combat = _make_combat()
    npc = _make_participant("Mob", CombatParticipantType.NPC)
    healer = _make_participant("Healer")
    tank = _make_participant("Tank")
    combat.participants = {p.participant_id: p for p in (npc, healer, tank)}
    aggro_threat.add_damage_threat(combat, npc.participant_id, healer.participant_id, 10.0)
    aggro_threat.add_damage_threat(combat, npc.participant_id, tank.participant_id, 8.0)
    combat.npc_current_target[npc.participant_id] = healer.participant_id
    service = MagicMock()
    no_integration: MagicMock = MagicMock(return_value=None)
    service.get_npc_combat_integration_service = no_integration
    service.handle_combat_completion = AsyncMock()

    _ = await resolve_stopped_swing(service, combat, npc, tank, HitOutcome.DODGED)
    target_id, did_switch = aggro_threat.update_aggro(combat, npc, "room_1", combat.participants, stability_margin=0.10)

    assert (target_id, did_switch) == (tank.participant_id, True)
