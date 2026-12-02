"""The last legacy writers of ``players`` row values, as player registry units (ADR-029 step 8c-ii).

Teleport (``PlayerService.update_player_location``), admin grant and revoke (``UserManager``) and ``last_active``
(connect and the connection's seen-mark, through the persistence layer) each used to load the whole row and save it
back, or run their own SQL update. Each now writes only its own column through the registry.
"""

from __future__ import annotations

import json
import uuid
from datetime import UTC, datetime
from types import SimpleNamespace
from typing import cast

import pytest

from server.async_persistence import AsyncPersistenceLayer
from server.container.bundles.combat import make_last_active_toucher
from server.game.player_service import PlayerService
from server.models.room import Room
from server.services.user_manager import UserManager
from server.tests.fixtures.shared.player_registry import FakeDatabase, LucidityHarness, lucidity_registry

FOYER = "earth_arkhamcity_sanitarium_room_foyer_001"
WARD = "earth_arkhamcity_sanitarium_room_ward_001"


def _row_changes(db: FakeDatabase) -> tuple[dict[str, object], dict[str, object]]:
    """The columns and stats keys of the one ``update_player_row`` call the units made."""
    writes = [params for params in db.executed if params is not None and "changes" in params]
    assert len(writes) == 1, writes
    return (
        cast(dict[str, object], json.loads(str(writes[0]["changes"]))),
        cast(dict[str, object], json.loads(str(writes[0]["stats_changes"]))),
    )


class _Lookup:
    """What update_player_location reads from the persistence layer: the destination room and the named player."""

    def __init__(self, player_id: uuid.UUID, room: Room | None = None) -> None:
        self.player: SimpleNamespace = SimpleNamespace(player_id=str(player_id), name="Seeker")
        self.room: Room | None = room

    def get_room_by_id(self, room_id: str) -> Room | None:
        _ = room_id
        return self.room

    async def get_player_by_name(self, name: str) -> SimpleNamespace | None:
        return self.player if name == "Seeker" else None


def _seeker() -> tuple[uuid.UUID, LucidityHarness]:
    player_id = uuid.uuid4()
    return player_id, lucidity_registry({player_id: None}, row={"current_room_id": FOYER})


@pytest.mark.asyncio
async def test_teleport_writes_only_the_room_in_one_sync_unit() -> None:
    player_id, harness = _seeker()
    service = PlayerService(_Lookup(player_id), player_registry=harness.registry)

    assert await service.update_player_location("Seeker", WARD) is True

    assert harness.room(player_id) == WARD
    assert harness.db.commits == 1
    assert _row_changes(harness.db) == ({"current_room_id": WARD}, {})


@pytest.mark.asyncio
async def test_teleport_into_an_instance_clone_is_allowed() -> None:
    player_id, harness = _seeker()
    clone_id = f"instance_{uuid.uuid4()}_{WARD}"
    clone = Room({"id": clone_id, "attributes": {"instance_template_id": "tutorial_sanitarium"}})
    service = PlayerService(_Lookup(player_id, clone), player_registry=harness.registry)

    assert await service.update_player_location("Seeker", clone_id) is True
    assert harness.room(player_id) == clone_id


@pytest.mark.asyncio
async def test_teleport_without_a_registry_refuses_and_writes_nothing() -> None:
    player_id, harness = _seeker()

    with pytest.raises(RuntimeError, match="registry not wired"):
        _ = await PlayerService(_Lookup(player_id)).update_player_location("Seeker", WARD)

    assert harness.db.commits == 0


@pytest.mark.asyncio
@pytest.mark.parametrize(("granted", "stored"), [(True, 1), (False, 0)])
async def test_admin_status_is_one_sync_column_write(granted: bool, stored: int) -> None:
    player_id = uuid.uuid4()
    harness = lucidity_registry({player_id: None}, row={"is_admin": 1 - stored})
    manager = UserManager(player_registry=harness.registry)

    changed = await (manager.add_admin(player_id, "Seeker") if granted else manager.remove_admin(player_id, "Seeker"))

    assert changed is True
    assert manager.is_admin_sync(player_id) is granted
    assert harness.db.commits == 1
    assert _row_changes(harness.db) == ({"is_admin": stored}, {})


@pytest.mark.asyncio
async def test_admin_grant_for_an_unknown_player_fails_and_caches_nothing() -> None:
    manager = UserManager(player_registry=lucidity_registry({}).registry)
    stranger = uuid.uuid4()

    assert await manager.add_admin(stranger, "Nobody") is False
    assert manager.is_admin_sync(stranger) is False


@pytest.mark.asyncio
async def test_last_active_is_a_lazy_unit_the_sweep_writes() -> None:
    player_id, harness = _seeker()
    when = datetime(2026, 11, 30, 12, 0, tzinfo=UTC)

    await make_last_active_toucher(harness.registry)(player_id, when)
    assert harness.db.commits == 0  # lazy: nothing is written until the sweep

    assert await harness.registry.flush_dirty() == 1

    assert _row_changes(harness.db) == ({"last_active": when.isoformat()}, {})


@pytest.mark.asyncio
async def test_the_persistence_layer_records_last_active_through_the_toucher() -> None:
    layer = AsyncPersistenceLayer(_skip_room_cache=True)
    touched: list[tuple[uuid.UUID, datetime]] = []

    async def toucher(player_id: uuid.UUID, when: datetime) -> None:
        touched.append((player_id, when))

    player_id = uuid.uuid4()
    when = datetime(2026, 11, 30, 12, 0, tzinfo=UTC)
    layer.set_last_active_toucher(toucher)
    await layer.update_player_last_active(player_id, when)
    await layer.update_player_last_active(player_id)

    assert touched[0] == (player_id, when)
    assert touched[1][0] == player_id and touched[1][1] > when


@pytest.mark.asyncio
async def test_the_persistence_layer_refuses_last_active_when_not_wired() -> None:
    with pytest.raises(RuntimeError, match="not wired"):
        await AsyncPersistenceLayer(_skip_room_cache=True).update_player_last_active(uuid.uuid4())
