"""Players read through the registry are the same snapshot the repository builds (ADR-029 steps 9d-1c, 9e-9b).

The persistence layer's by-id, by-name and batch reads now answer from the player registry. Every reader and test that
used them is unchanged, so the snapshot has to match the repository's row mapping field for field, and a reader that
runs inside a registry unit that does not hold the player has to get the database read it always had.
"""

from __future__ import annotations

import uuid
from datetime import UTC, datetime
from types import SimpleNamespace

import pytest

from server.game.player_registry.player_reader import RegistryPlayerReader, player_from_view
from server.models.player_snapshot import PlayerSnapshot
from server.persistence.repositories.player_repository_mappers import row_to_player
from server.tests.fixtures.shared.player_registry import LucidityHarness, aggregate, lucidity_registry, raw_row

HEAD = {"head": {"item_id": "hat", "item_name": "Hat", "slot_type": "head", "quantity": 1}}
WHEN = datetime(2026, 12, 4, 12, 0, tzinfo=UTC)


def _as_the_database_returns_it(raw: dict[str, object]) -> SimpleNamespace:
    """The row ``get_player_by_id`` returns for the same player: the carried stacks are also ``inventory_json``."""
    return SimpleNamespace(inventory_json=raw["inventory"], **raw)


def _fields(player: PlayerSnapshot) -> dict[str, object]:
    return {
        "player_id": player.player_id,
        "user_id": player.user_id,
        "name": player.name,
        "current_room_id": player.current_room_id,
        "respawn_room_id": player.respawn_room_id,
        "experience_points": player.experience_points,
        "level": player.level,
        "is_admin": player.is_admin,
        "profession_id": player.profession_id,
        "created_at": player.created_at,
        "last_active": player.last_active,
        "is_deleted": player.is_deleted,
        "deleted_at": player.deleted_at,
        "tutorial_instance_id": player.tutorial_instance_id,
        "player_flags": player.player_flags,
        "stats": player.get_stats(),
        "inventory": player.get_inventory(),
        "equipped": player.get_equipped_items(),
    }


@pytest.mark.parametrize(
    "overrides",
    [
        {},
        {
            "is_admin": 1,
            "level": 4,
            "experience_points": 90,
            "profession_id": 3,
            "tutorial_instance_id": "tut-1",
            "player_flags": 1,
        },
        {"equipped_json": '{"head": {"item_id": "hat", "item_name": "Hat", "slot_type": "head", "quantity": 1}}'},
        {"created_at": WHEN, "last_active": WHEN, "is_deleted": True, "deleted_at": WHEN},
        {"respawn_room_id": None, "profession_id": None},
    ],
)
def test_a_snapshot_matches_what_the_repository_builds_from_the_same_row(overrides: dict[str, object]) -> None:
    raw = raw_row(uuid.uuid4(), **overrides)

    from_registry = player_from_view(aggregate(raw))
    from_row = row_to_player(_as_the_database_returns_it(raw))

    assert type(from_registry) is PlayerSnapshot and type(from_row) is PlayerSnapshot
    assert _fields(from_registry) == _fields(from_row)


def test_a_snapshot_is_a_copy_the_registry_does_not_see_changes_to() -> None:
    view = aggregate(raw_row(uuid.uuid4(), stats={"current_dp": 20, "max_dp": 20}))

    snapshot = player_from_view(view)
    snapshot.get_stats()["current_dp"] = 1
    snapshot.set_inventory([])

    assert view.row.stats["current_dp"] == 20
    assert len(view.inventory.carried) == 1


def _two() -> tuple[uuid.UUID, uuid.UUID, LucidityHarness]:
    first, second = uuid.uuid4(), uuid.uuid4()
    return first, second, lucidity_registry({first: None, second: None}, row={"name": "Seeker"})


async def _nobody_else(_key: object) -> None:
    raise AssertionError("the database read must not be used")


@pytest.mark.asyncio
async def test_a_player_by_id_comes_from_the_registry_and_an_unknown_id_is_none() -> None:
    first, _second, harness = _two()
    reader = RegistryPlayerReader(harness.registry)

    found = await reader.by_id(first, _nobody_else)
    missing = await reader.by_id(uuid.uuid4(), _nobody_else)

    assert found is not None and found.player_id == str(first) and found.name == "Seeker"
    assert missing is None


@pytest.mark.asyncio
async def test_a_string_id_reads_the_same_player_and_sees_its_changes() -> None:
    """Callers pass ``Player.player_id`` (a string). It must not load a second copy that never sees a move."""
    first, _second, harness = _two()
    reader = RegistryPlayerReader(harness.registry)

    before = await reader.by_id(str(first), _nobody_else)
    async with harness.registry.mutate(first) as player:  # pylint: disable=contextmanager-generator-missing-cleanup  # Reason: @asynccontextmanager always drives this generator to completion; pylint cannot see through the wrapper
        player.row.set_current_room_id("room_elsewhere")
    after = await reader.by_id(str(first), _nobody_else)

    assert before is not None and after is not None
    assert after.current_room_id == "room_elsewhere"
    assert harness.registry.is_loaded(first)


@pytest.mark.asyncio
async def test_an_id_that_is_not_a_uuid_is_no_player() -> None:
    _first, _second, harness = _two()

    assert await RegistryPlayerReader(harness.registry).by_id("not-a-uuid", _nobody_else) is None


@pytest.mark.asyncio
async def test_a_player_by_name_resolves_the_name_then_reads_the_registry() -> None:
    first, _second, harness = _two()
    harness.db.row = {"player_id": str(first)}
    reader = RegistryPlayerReader(harness.registry)

    found = await reader.by_name("seeker", _nobody_else)

    assert found is not None and found.player_id == str(first)


@pytest.mark.asyncio
async def test_a_name_nobody_has_is_none() -> None:
    _first, _second, harness = _two()
    harness.db.row = None

    assert await RegistryPlayerReader(harness.registry).by_name("nobody", _nobody_else) is None


@pytest.mark.asyncio
async def test_inside_a_unit_that_does_not_hold_the_player_the_database_read_answers() -> None:
    """The registry refuses to load a second player mid-unit, so a reader there gets the read it always had."""
    first, second, harness = _two()
    reader = RegistryPlayerReader(harness.registry)
    fallback = PlayerSnapshot(player_id=str(second), user_id="u", name="FromTheDatabase")
    asked: list[uuid.UUID] = []

    async def database_read(player_id: uuid.UUID) -> PlayerSnapshot | None:
        asked.append(player_id)
        return fallback

    async with harness.registry.mutate(first):
        other = await reader.by_id(second, database_read)
        held = await reader.by_id(first, _nobody_else)  # the held player is the registry's own copy

    assert other is fallback and asked == [second]
    assert held is not None and held.name == "Seeker"


@pytest.mark.asyncio
async def test_a_name_looked_up_inside_a_unit_that_does_not_hold_the_player_falls_back_too() -> None:
    first, second, harness = _two()
    harness.db.row = {"player_id": str(second)}
    fallback = PlayerSnapshot(player_id=str(second), user_id="u", name="FromTheDatabase")

    async def database_read(name: str) -> PlayerSnapshot | None:
        return fallback if name == "seeker" else None

    async with harness.registry.mutate(first):
        found = await RegistryPlayerReader(harness.registry).by_name("seeker", database_read)

    assert found is fallback


@pytest.mark.asyncio
async def test_a_batch_of_loaded_players_never_touches_the_database() -> None:
    first, second, harness = _two()
    _ = await harness.registry.get(first), await harness.registry.get(second)

    found = await RegistryPlayerReader(harness.registry).many([first, second], _nobody_else_batch)

    assert set(found) == {first, second}


@pytest.mark.asyncio
async def test_a_batch_reads_the_players_that_are_not_loaded_in_one_database_query() -> None:
    """Loading is several queries a player, so the unloaded ones use the repository's single batch read."""
    first, second, harness = _two()
    third = uuid.uuid4()
    _ = await harness.registry.get(first)
    asked: list[list[uuid.UUID]] = []

    def stored(player_id: uuid.UUID) -> PlayerSnapshot:
        return PlayerSnapshot(player_id=str(player_id), user_id="u", name="FromTheDatabase")

    async def database_batch(ids: list[uuid.UUID]) -> list[PlayerSnapshot]:
        asked.append(ids)
        return [stored(player_id) for player_id in ids]

    mixed = await RegistryPlayerReader(harness.registry).many([first, second, third], database_batch)

    assert asked == [[second, third]]
    assert mixed[first].name == "Seeker" and mixed[second].name == "FromTheDatabase"
    assert harness.registry.peek(second) is None  # not loaded, so not held for the idle TTL


async def _nobody_else_batch(_ids: list[uuid.UUID]) -> list[PlayerSnapshot]:
    raise AssertionError("the database read must not be used")


@pytest.mark.asyncio
async def test_fresh_swaps_in_the_registrys_copy_of_held_players_only_and_keeps_the_order() -> None:
    """A list read's rows come back in order; the ones the registry holds are its copy, the rest are untouched."""
    first, second, harness = _two()
    stranger = PlayerSnapshot(player_id=str(uuid.uuid4()), user_id="u", name="OnlyInTheDatabase")
    _ = await harness.registry.get(first)
    rows = [
        PlayerSnapshot(player_id=str(second), user_id="u", name="Row2"),
        PlayerSnapshot(player_id=str(first), user_id="u", name="StaleRow"),  # str id, as callers' rows have
        stranger,
    ]

    result = RegistryPlayerReader(harness.registry).fresh(rows)

    assert [player.player_id for player in result] == [str(second), str(first), stranger.player_id]
    assert result[0] is rows[0] and result[2] is stranger  # `second` is not held, `stranger` does not exist
    assert result[1] is not rows[1] and result[1].name == "Seeker"  # `first` is held: the registry's copy
    assert not harness.registry.is_loaded(second)  # nobody is loaded by looking


def test_fresh_of_nothing_is_nothing() -> None:
    _first, _second, harness = _two()

    assert RegistryPlayerReader(harness.registry).fresh([]) == []
