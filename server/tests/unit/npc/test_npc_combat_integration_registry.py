"""NPC combat integration reads players through the player registry (ADR-029 step 9c).

The integration only needs to know whether a target is a player and what their stats and name are, so it reads a
``PlayerView`` and never loads or saves a row. These tests run it on the registry harness and check what it decides
and publishes, not how it asks.
"""

from __future__ import annotations

import uuid
from types import SimpleNamespace
from typing import cast
from unittest.mock import AsyncMock, patch

import pytest

from server.async_persistence import AsyncPersistenceLayer
from server.events import EventBus
from server.events.combat_events import PlayerAttackedEvent
from server.events.event_types import NPCAttacked, PlayerDPUpdated
from server.exceptions import ValidationError
from server.game.mechanics import GameMechanicsService
from server.npc.combat_integration import NPCCombatIntegration
from server.tests.fixtures.shared.player_registry import LucidityHarness, lucidity_registry

STATS = {"current_dp": 9, "max_dp": 20, "strength": 40, "constitution": 45}


class _Bus:
    """Collects what the integration publishes on the event bus."""

    def __init__(self) -> None:
        self.events: list[object] = []

    def publish(self, event: object) -> None:
        self.events.append(event)


class _Publisher:
    """Stands in for the combat event publisher that forwards player_attacked to NATS."""

    def __init__(self) -> None:
        self.attacked: list[PlayerAttackedEvent] = []

    async def publish_player_attacked(self, event: PlayerAttackedEvent) -> bool:
        self.attacked.append(event)
        return True


class _Mechanics:
    """Records the kill effects the integration asks the game mechanics for."""

    def __init__(self) -> None:
        self.calls: list[tuple[str, str, int]] = []

    async def gain_occult_knowledge(self, player_id: str, amount: int, source: str) -> tuple[bool, None]:
        _ = source
        self.calls.append(("occult", player_id, amount))
        return True, None

    async def apply_lucidity_loss(self, player_id: str, amount: int, source: str) -> tuple[bool, None]:
        _ = source
        self.calls.append(("lucidity", player_id, amount))
        return True, None


def _player(**stats: int) -> tuple[uuid.UUID, LucidityHarness]:
    player_id = uuid.uuid4()
    seeded: dict[str, object] = {**STATS, **stats}
    return player_id, lucidity_registry({player_id: None}, stats=seeded, row={"name": "Investigator"})


def _integration(harness: LucidityHarness | None) -> tuple[NPCCombatIntegration, _Bus]:
    bus = _Bus()
    integration = NPCCombatIntegration(
        event_bus=cast(EventBus, cast(object, bus)),
        async_persistence=AsyncPersistenceLayer(_skip_room_cache=True),
        player_registry=harness.registry if harness is not None else None,
    )
    return integration, bus


def _stranger() -> LucidityHarness:
    """A registry that knows nobody: every target is an NPC or a stale id."""
    return lucidity_registry({})


@pytest.mark.asyncio
async def test_a_target_that_is_not_a_player_takes_npc_style_effects() -> None:
    integration, _bus = _integration(_stranger())

    assert await integration.apply_combat_effects(str(uuid.uuid4()), 5, "physical") is True


@pytest.mark.asyncio
async def test_a_player_target_gets_player_combat_effects() -> None:
    player_id, harness = _player()
    integration, _bus = _integration(harness)

    with patch.object(
        integration, "_apply_player_combat_effects", new_callable=AsyncMock, return_value=True
    ) as effects:
        assert await integration.apply_combat_effects(str(player_id), 4, "mental") is True

    effects.assert_awaited_once_with(str(player_id), 4, "mental")


@pytest.mark.asyncio
async def test_a_validation_error_while_reading_the_player_applies_nothing() -> None:
    integration, _bus = _integration(_stranger())

    with patch.object(integration, "_player_view", new_callable=AsyncMock, side_effect=ValidationError("bad")):
        assert await integration.apply_combat_effects(str(uuid.uuid4()), 1, "physical") is False


@pytest.mark.asyncio
async def test_an_attribute_error_while_reading_the_player_is_raised() -> None:
    integration, _bus = _integration(_stranger())

    with (
        patch.object(integration, "_player_view", new_callable=AsyncMock, side_effect=AttributeError("missing")),
        pytest.raises(AttributeError),
    ):
        _ = await integration.apply_combat_effects(str(uuid.uuid4()), 1, "physical")


@pytest.mark.asyncio
async def test_reading_a_player_without_a_registry_refuses_instead_of_reading_around_it() -> None:
    integration, _bus = _integration(None)

    with pytest.raises(RuntimeError, match="registry not wired"):
        _ = await integration.apply_combat_effects(str(uuid.uuid4()), 1, "physical")
    assert integration.calculate_damage({"strength": 50}, {}, weapon_damage=3) >= 1  # no player read, so no registry


@pytest.mark.asyncio
@pytest.mark.parametrize(("dp", "attacks"), [(50, True), (1, True), (0, False), (-6, False)])
async def test_npc_attack_only_proceeds_while_the_player_is_above_zero_dp(dp: int, attacks: bool) -> None:
    """#1058: a mob neither opens nor rejoins a fight with a downed player; it resumes once they are healed."""
    player_id, harness = _player(current_dp=dp)
    integration, _bus = _integration(harness)

    with patch.object(
        integration, "_try_delegate_npc_attack_to_combat_service", new_callable=AsyncMock, return_value=True
    ) as delegate:
        ok = await integration.handle_npc_attack("npc-1", str(player_id), "room-1", 5)

    assert ok is attacks
    assert delegate.await_count == (1 if attacks else 0)


@pytest.mark.asyncio
async def test_npc_attack_on_an_unknown_player_is_not_blocked() -> None:
    """A target that is not a loadable player (an NPC, a stale id) is treated as attackable."""
    integration, _bus = _integration(_stranger())

    with patch.object(
        integration, "_try_delegate_npc_attack_to_combat_service", new_callable=AsyncMock, return_value=True
    ) as delegate:
        assert await integration.handle_npc_attack("npc-1", str(uuid.uuid4()), "room-1", 5) is True

    delegate.assert_awaited_once()


@pytest.mark.asyncio
async def test_a_direct_attack_on_a_player_publishes_its_dp_update_and_the_attack_to_nats() -> None:
    player_id, harness = _player()
    integration, bus = _integration(harness)
    publisher = _Publisher()

    with (
        patch.object(
            integration, "_try_delegate_npc_attack_to_combat_service", new_callable=AsyncMock, return_value=None
        ),
        patch.object(integration, "_is_target_in_login_grace_period", return_value=False),
        patch.object(integration, "apply_combat_effects", new_callable=AsyncMock, return_value=True),
        patch.object(integration, "_get_combat_event_publisher", return_value=publisher),
    ):
        assert await integration.handle_npc_attack("npc_ghoul", str(player_id), "room_a", 5) is True

    [dp_update] = [event for event in bus.events if isinstance(event, PlayerDPUpdated)]
    assert (dp_update.player_id, dp_update.new_dp, dp_update.max_dp, dp_update.room_id) == (player_id, 9, 20, "room_a")
    assert dp_update.old_dp == dp_update.new_dp + dp_update.damage_taken
    assert any(isinstance(event, NPCAttacked) for event in bus.events)
    [attacked] = publisher.attacked
    assert (attacked.target_id, attacked.target_name, attacked.target_current_dp) == (player_id, "Investigator", 9)
    assert attacked.damage == dp_update.damage_taken


@pytest.mark.asyncio
async def test_a_direct_attack_on_a_non_player_publishes_no_player_events() -> None:
    integration, bus = _integration(_stranger())
    publisher = _Publisher()

    with (
        patch.object(
            integration, "_try_delegate_npc_attack_to_combat_service", new_callable=AsyncMock, return_value=None
        ),
        patch.object(integration, "_is_target_in_login_grace_period", return_value=False),
        patch.object(integration, "apply_combat_effects", new_callable=AsyncMock, return_value=True),
        patch.object(integration, "_get_combat_event_publisher", return_value=publisher),
    ):
        assert await integration.handle_npc_attack("npc_ghoul", str(uuid.uuid4()), "room_a", 5) is True

    assert not any(isinstance(event, PlayerDPUpdated) for event in bus.events)
    assert publisher.attacked == []


@pytest.mark.asyncio
async def test_a_player_killer_gets_the_kill_effects() -> None:
    killer_id, harness = _player()
    integration, _bus = _integration(harness)
    mechanics = _Mechanics()

    with patch.object(integration, "_game_mechanics", cast(GameMechanicsService, cast(object, mechanics))):
        assert await integration.handle_npc_death("npc_x", "room_1", killer_id=str(killer_id)) is True

    assert mechanics.calls == [("occult", str(killer_id), 5), ("lucidity", str(killer_id), 2)]


@pytest.mark.asyncio
async def test_a_killer_that_is_not_a_player_gets_no_kill_effects() -> None:
    integration, _bus = _integration(_stranger())
    mechanics = _Mechanics()

    with patch.object(integration, "_game_mechanics", cast(GameMechanicsService, cast(object, mechanics))):
        assert await integration.handle_npc_death("npc_x", "room_1", killer_id=str(uuid.uuid4())) is True

    assert mechanics.calls == []


@pytest.mark.asyncio
async def test_combat_stats_of_a_player_come_from_the_registry() -> None:
    player_id, harness = _player(current_dp=8)
    integration, _bus = _integration(harness)

    stats = await integration.get_combat_stats(str(player_id))

    assert (stats["dp"], stats["max_dp"]) == (8, 20)


@pytest.mark.asyncio
async def test_combat_stats_of_an_entity_that_is_not_a_player_fall_back_to_the_npcs_own() -> None:
    integration, _bus = _integration(_stranger())
    target = str(uuid.uuid4())

    assert await integration.get_combat_stats(target) == {}
    assert (await integration.get_combat_stats(target, npc_stats={"hp": 5})).get("hp") == 5


@pytest.mark.asyncio
async def test_combat_stats_are_empty_when_reading_the_player_fails() -> None:
    integration, _bus = _integration(_stranger())

    with patch.object(integration, "_player_view", new_callable=AsyncMock, side_effect=TypeError("bad")):
        assert await integration.get_combat_stats(str(uuid.uuid4())) == {}


@pytest.mark.asyncio
@pytest.mark.parametrize(("dp", "down"), [(1, False), (0, True), (-6, True)])
async def test_is_player_off_limits_reads_only_loaded_players(dp: int, down: bool) -> None:
    """#1068: the mob's synchronous room scan sees a loaded player's DP; an unloaded one counts as attackable."""
    player_id, harness = _player(current_dp=dp)
    integration, _bus = _integration(harness)

    assert integration.is_player_off_limits(str(player_id)) is False  # not loaded yet
    _ = await harness.registry.get(player_id)

    assert integration.is_player_off_limits(str(player_id)) is down
    assert integration.is_player_off_limits("not-a-uuid") is False


def test_a_player_in_login_grace_period_is_off_limits() -> None:
    """#1068: the room scan must pass over a warded player too, or the mob idles on the refused attack."""
    warded, other = uuid.uuid4(), uuid.uuid4()
    integration, _bus = _integration(_stranger())
    manager = SimpleNamespace(login_grace_period_players={warded: None})
    config = SimpleNamespace(_app_instance=SimpleNamespace(state=SimpleNamespace(connection_manager=manager)))

    with patch("server.npc.combat_integration_base.get_config", return_value=config):
        assert integration.is_player_off_limits(str(warded)) is True
        assert integration.is_player_off_limits(str(other)) is False
