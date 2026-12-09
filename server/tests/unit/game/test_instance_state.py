"""Unit tests for instance_state: clearing what belongs only to a dead instance from a player."""

import json
import uuid
from collections.abc import Iterable
from typing import cast
from unittest.mock import AsyncMock, patch

import pytest

from server.constants.lucidity import STARTING_LCD
from server.game.instance_state import (
    _reset_dp_and_lucidity,  # pyright: ignore[reportPrivateUsage]
    clear_lost_instance_items,
    restart_instance_run,
    strip_instance_bound_items,
)
from server.game.items.constants import INSTANCE_BOUND_FLAG
from server.game.player_registry import DbSession, LucidityData, PlayerAggregate, PlayerRegistry
from server.models.player_snapshot import PlayerSnapshot
from server.services.lucidity_service import resolve_tier
from server.tests.fixtures.shared.player_registry import FakeDatabase, aggregate, lucidity_registry, raw_row

# restart_instance_run only hands the registry on to _reset_dp_and_lucidity, which these tests patch.
REGISTRY = cast(PlayerRegistry, object())


def _player() -> PlayerSnapshot:
    return PlayerSnapshot(user_id="u", player_id=str(uuid.uuid4()), name="Tester")


def _stack(item_id: str, *flags: str) -> dict[str, object]:
    stack: dict[str, object] = {
        "item_id": item_id,
        "prototype_id": item_id,
        "item_name": item_id.replace("_", " ").title(),
        "slot_type": "inventory",
        "quantity": 1,
    }
    if flags:
        stack["flags"] = list(flags)
    return stack


def _world(
    carried: list[dict[str, object]] | None, equipped: dict[str, object] | None = None
) -> tuple[PlayerRegistry, FakeDatabase, uuid.UUID]:
    """A registry whose one player starts with ``carried`` and ``equipped`` (ADR-029); None: no such player."""
    db = FakeDatabase()
    player_id = uuid.uuid4()

    async def load(_session: DbSession, pid: uuid.UUID) -> PlayerAggregate | None:
        if carried is None:
            return None
        return aggregate(raw_row(pid, inventory=json.dumps(carried), equipped_json=json.dumps(equipped or {})))

    return PlayerRegistry(db.session, loader=load), db, player_id


def _committed(db: FakeDatabase) -> tuple[list[dict[str, object]], dict[str, object]]:
    write = db.last_inventory_write()
    assert write is not None, "nothing was committed"
    return (
        cast(list[dict[str, object]], json.loads(str(write["inventory_json"]))),
        cast(dict[str, object], json.loads(str(write["equipped_json"]))),
    )


async def test_strips_instance_bound_items_from_the_inventory_and_keeps_the_rest() -> None:
    registry, db, player_id = _world(
        [_stack("lantern"), _stack("jade_amulet", INSTANCE_BOUND_FLAG), _stack("tonic", "CONSUMABLE")]
    )

    stripped = await strip_instance_bound_items(registry, player_id)

    assert stripped.removed == 1
    carried, _equipped = _committed(db)
    assert [stack["item_id"] for stack in carried] == ["lantern", "tonic"]
    assert [stack["item_id"] for stack in stripped.carried] == ["lantern", "tonic"]  # what the caller mirrors
    assert db.commits == 1


async def test_strips_instance_bound_items_inside_a_carried_container() -> None:
    backpack = _stack("backpack")
    backpack["inner_container"] = {
        "capacity_slots": 10,
        "items": [_stack("jade_amulet", INSTANCE_BOUND_FLAG), _stack("bandage")],
    }
    registry, db, player_id = _world([backpack])

    assert (await strip_instance_bound_items(registry, player_id)).removed == 1

    [kept], _equipped = _committed(db)
    assert kept["item_id"] == "backpack"
    inner = cast(dict[str, list[dict[str, object]]], kept["inner_container"])
    assert [item["item_id"] for item in inner["items"]] == ["bandage"]


async def test_strips_instance_bound_items_that_are_equipped() -> None:
    registry, db, player_id = _world(
        [], {"amulet": _stack("jade_amulet", INSTANCE_BOUND_FLAG), "main_hand": _stack("cane")}
    )

    assert (await strip_instance_bound_items(registry, player_id)).removed == 1

    _carried, equipped = _committed(db)
    assert list(equipped) == ["main_hand"]


async def test_nothing_to_strip_writes_nothing() -> None:
    registry, db, player_id = _world([_stack("lantern")])

    stripped = await strip_instance_bound_items(registry, player_id)

    assert stripped.removed == 0
    assert db.executed == []


async def test_clearing_lost_instance_items_mirrors_the_commit_onto_the_connections_copy() -> None:
    registry, db, player_id = _world([_stack("lantern"), _stack("jade_amulet", INSTANCE_BOUND_FLAG)])
    player = PlayerSnapshot(user_id="u", player_id=str(player_id), name="Restarted")
    player.set_inventory([_stack("lantern"), _stack("jade_amulet", INSTANCE_BOUND_FLAG)])

    await clear_lost_instance_items(registry, player)

    assert [stack["item_id"] for stack in _committed(db)[0]] == ["lantern"]
    assert [stack["item_id"] for stack in player.get_inventory()] == ["lantern"]


async def test_clearing_lost_instance_items_without_a_registry_or_on_failure_keeps_the_player_and_never_raises() -> (
    None
):
    player = PlayerSnapshot(user_id="u", player_id=str(uuid.uuid4()), name="Restarted")
    player.set_inventory([_stack("jade_amulet", INSTANCE_BOUND_FLAG)])

    await clear_lost_instance_items(None, player)
    failing, _db, _player_id = _world(None)  # no such player: the strip raises inside
    await clear_lost_instance_items(failing, player)

    assert [stack["item_id"] for stack in player.get_inventory()] == ["jade_amulet"]


class _Quests:
    """Records the quest reset a run restart asks for."""

    calls: list[tuple[uuid.UUID, list[str]]]
    _error: Exception | None

    def __init__(self, error: Exception | None = None) -> None:
        self.calls = []
        self._error = error

    async def reset_offered_quests(self, player_id: uuid.UUID, room_ids: Iterable[str]) -> list[str]:
        self.calls.append((player_id, list(room_ids)))
        if self._error:
            raise self._error
        return []


@pytest.mark.asyncio
async def test_restart_instance_run_restores_dp_keeps_corruption_and_resets_lucidity_and_quests() -> None:
    player = _player()
    player.set_stats({"current_dp": 1, "max_dp": 100, "corruption": 3})
    quests = _Quests()

    with patch("server.game.instance_state._reset_dp_and_lucidity", new=AsyncMock()) as reset_lucidity:
        await restart_instance_run(player, ["square", "walk"], quests, REGISTRY)

    stats = player.get_stats()
    assert stats["current_dp"] == 100
    assert stats["corruption"] == 3
    reset_lucidity.assert_awaited_once_with(REGISTRY, uuid.UUID(str(player.player_id)))
    assert quests.calls == [(uuid.UUID(str(player.player_id)), ["square", "walk"])]


@pytest.mark.asyncio
async def test_reset_dp_and_lucidity_restores_full_dp_and_the_starting_lucidity_in_the_registry() -> None:
    """DP's only writer is the registry (ADR-029 step 6a): the reconnect's save of ``player`` no longer writes it."""
    player_id = uuid.uuid4()
    harness = lucidity_registry(
        {player_id: LucidityData(12, "fractured")}, stats={"current_dp": 5, "max_dp": 20, "position": "lying"}
    )

    with patch("server.services.lucidity_tier_cache.lucidity_tier_cache.set_tier") as set_tier:
        await _reset_dp_and_lucidity(harness.registry, player_id)

    assert (harness.lucidity(player_id).lcd, harness.lucidity(player_id).tier) == (
        STARTING_LCD,
        resolve_tier(STARTING_LCD),
    )
    assert (harness.stats(player_id)["current_dp"], harness.stats(player_id)["position"]) == (20, "standing")
    assert harness.db.commits == 1  # DP is sync, and the lucidity commits with it
    set_tier.assert_called_once_with(player_id, resolve_tier(STARTING_LCD))


@pytest.mark.asyncio
async def test_restart_instance_run_without_a_registry_keeps_lucidity_but_resets_the_rest() -> None:
    player = _player()
    player.set_stats({"current_dp": 1, "max_dp": 100})
    quests = _Quests()

    with patch("server.game.instance_state._reset_dp_and_lucidity", new=AsyncMock()) as reset_lucidity:
        await restart_instance_run(player, ["square"], quests, None)

    reset_lucidity.assert_not_awaited()
    assert player.get_stats()["current_dp"] == 100
    assert len(quests.calls) == 1


@pytest.mark.asyncio
async def test_restart_instance_run_survives_a_failing_lucidity_or_quest_reset() -> None:
    player = _player()
    player.set_stats({"current_dp": 1, "max_dp": 100})
    quests = _Quests(error=RuntimeError("db down"))

    with patch("server.game.instance_state._reset_dp_and_lucidity", new=AsyncMock(side_effect=RuntimeError("db down"))):
        await restart_instance_run(player, ["square"], quests, REGISTRY)

    assert player.get_stats()["current_dp"] == 100
    assert len(quests.calls) == 1  # the quest reset still ran after the lucidity failure


@pytest.mark.asyncio
async def test_restart_instance_run_without_a_quest_service_still_restores_dp() -> None:
    player = _player()
    player.set_stats({"current_dp": 1, "max_dp": 100})

    with patch("server.game.instance_state._reset_dp_and_lucidity", new=AsyncMock()):
        await restart_instance_run(player, ["square"], None, REGISTRY)

    assert player.get_stats()["current_dp"] == 100
