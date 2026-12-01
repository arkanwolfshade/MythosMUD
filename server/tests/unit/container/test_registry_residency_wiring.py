"""How the game bundle wires the player registry's residency (ADR-029 step 8d).

The connection manager's online roster (disconnect grace included) is what pins a player, and a saved room that no
longer exists is repaired as the player loads: a resident aggregate must never hold a room the repository's own read
has already replaced.
"""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from types import SimpleNamespace
from typing import TYPE_CHECKING, cast
from unittest.mock import patch

import pytest

from server.async_persistence import AsyncPersistenceLayer
from server.container.bundles.game import GameBundle, make_pinned_players, make_room_checked_loader
from server.game.player_registry import DbSession, PlayerAggregate, PlayerRegistry
from server.models.room import Room
from server.tests.fixtures.shared.player_registry import FakeDatabase, aggregate, raw_row

if TYPE_CHECKING:
    from server.container.main import ApplicationContainer

FOYER = "earth_arkhamcity_sanitarium_room_foyer_001"
REMOVED = "earth_arkhamcity_sanitarium_room_removed_001"


@dataclass
class _Container:
    connection_manager: object = field(default=None)


def test_the_online_roster_is_what_pins_players() -> None:
    online = uuid.uuid4()
    roster: dict[uuid.UUID, object] = {}
    pinned = make_pinned_players(_Container(SimpleNamespace(online_players=roster)))

    assert online not in pinned()
    roster[online] = {}  # connected after the registry was built
    assert online in pinned()


def test_nobody_is_pinned_without_a_connection_manager() -> None:
    assert list(make_pinned_players(_Container())()) == []


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("saved_room", "tutorial_instance", "loaded_room"),
    [
        (REMOVED, None, FOYER),
        (FOYER, None, FOYER),
        (REMOVED, "instance-1", REMOVED),  # the tutorial reconnect places them
        (f"instance_{uuid.uuid4()}_{REMOVED}", None, None),  # an instance room is never in the cache
    ],
)
async def test_a_saved_room_that_no_longer_exists_is_repaired_as_the_player_loads(
    saved_room: str, tutorial_instance: str | None, loaded_room: str | None
) -> None:
    player_id = uuid.uuid4()
    row = raw_row(player_id, current_room_id=saved_room, tutorial_instance_id=tutorial_instance)

    async def load(_session: DbSession, _player_id: uuid.UUID) -> PlayerAggregate:
        return aggregate(row)

    database = FakeDatabase()
    registry = PlayerRegistry(database.session, loader=make_room_checked_loader({FOYER: object()}, load))
    expected = loaded_room or saved_room

    view = await registry.get(player_id)

    assert view is not None and view.row.current_room_id == expected
    assert await registry.flush_dirty() == (1 if expected != saved_room else 0)  # the repair is written lazily


@pytest.mark.asyncio
async def test_the_bundles_registry_pins_online_players_and_repairs_rooms_from_the_shared_cache() -> None:
    player_id = uuid.uuid4()
    roster: dict[uuid.UUID, object] = {player_id: {}}
    persistence = AsyncPersistenceLayer(_skip_room_cache=True)
    container = SimpleNamespace(
        event_bus=None, async_persistence=persistence, connection_manager=SimpleNamespace(online_players=roster)
    )

    async def load(_session: DbSession, _player_id: uuid.UUID) -> PlayerAggregate:
        return aggregate(raw_row(player_id, current_room_id=REMOVED))

    game = SimpleNamespace(
        save_interval=2,
        player_registry_idle_ttl_seconds=0.0,
        player_registry_flush_concurrency=1,
        player_registry_failure_alert_after=5,
    )
    database = FakeDatabase()
    bundle = GameBundle()
    with (
        patch("server.config.get_config", return_value=SimpleNamespace(game=game)),
        patch("server.database.get_session_maker", return_value=database.session),
        patch("server.game.player_registry.load_player_aggregate", load),
    ):
        bundle._init_player_registry(cast("ApplicationContainer", cast(object, container)))  # pyright: ignore[reportPrivateUsage]  # pylint: disable=protected-access  # Reason: TEST_DOUBLE - unit-testing the bundle's private wiring step  # Appropriate because: initialize() needs the whole app, and this step is where the registry is wired
    registry = bundle.player_registry
    assert registry is not None
    # Filled after the registry is built, as the startup warm-up does: the loader must see the same cache.
    cast(dict[str, Room], persistence.room_cache)[FOYER] = Room({"id": FOYER})

    view = await registry.get(player_id)

    assert view is not None and view.row.current_room_id == FOYER
    assert registry.is_loaded(player_id)  # online, so kept even with no idle TTL
    roster.clear()
    assert await registry.flush_dirty() == 1
    assert not registry.is_loaded(player_id)
