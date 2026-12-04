"""Unit tests for PlayerRegistry: units of work, locking, re-entrancy, sync and lazy writes, the sweep, eviction."""

from __future__ import annotations

import asyncio
import uuid
from collections.abc import Mapping
from unittest.mock import patch

import pytest

from server.events.event_types import BaseEvent, PlayerEnteredRoom
from server.game.player_registry import (
    DbSession,
    LockOrderError,
    PartWrite,
    PlayerNotFoundError,
    PlayerRegistry,
    RegistrySettings,
)
from server.game.player_registry.player_row import FIND_PLAYER_ID_BY_NAME_SQL
from server.schemas.shared import InventorySchemaValidationError

from .fakes import FakeDatabase, FakeLoader, raw_row

AMULET = {"item_id": "jade_amulet", "item_name": "Jade Amulet", "slot_type": "backpack", "quantity": 1}


class _Clock:
    def __init__(self) -> None:
        self.now: float = 1000.0

    def __call__(self) -> float:
        return self.now


def _registry(
    rows: dict[uuid.UUID, Mapping[str, object]],
    db: FakeDatabase | None = None,
    settings: RegistrySettings | None = None,
    online: set[uuid.UUID] | None = None,
) -> tuple[PlayerRegistry, FakeDatabase, list[BaseEvent], _Clock]:
    database = db or FakeDatabase()
    published: list[BaseEvent] = []
    clock = _Clock()
    pinned: set[uuid.UUID] = set() if online is None else online
    registry = PlayerRegistry(
        database.session,
        loader=FakeLoader(rows),
        publish=published.append,
        settings=settings,
        clock=clock,
        pinned=lambda: pinned,
    )
    return registry, database, published, clock


def _last_write(db: FakeDatabase) -> Mapping[str, object]:
    params = db.executed[-1]
    assert params is not None
    return params


def _one() -> tuple[uuid.UUID, dict[uuid.UUID, Mapping[str, object]]]:
    pid = uuid.uuid4()
    return pid, {pid: raw_row(pid)}


def _event(pid: uuid.UUID) -> PlayerEnteredRoom:
    return PlayerEnteredRoom(player_id=str(pid), room_id="room")


# ---- loading and reads ----


async def test_get_loads_once_and_peek_never_loads() -> None:
    pid, rows = _one()
    loader = FakeLoader(rows)
    db = FakeDatabase()
    registry = PlayerRegistry(db.session, loader=loader)

    assert registry.peek(pid) is None
    view = await registry.get(pid)
    again = await registry.get(pid)

    assert view is not None and view is again
    assert view.row.name == "Tester"
    assert loader.loads[pid] == 1
    assert registry.peek(pid) is view


async def test_unknown_player() -> None:
    registry, _db, _events, _clock = _registry({})
    assert await registry.get(uuid.uuid4()) is None
    with pytest.raises(PlayerNotFoundError):
        async with registry.mutate(uuid.uuid4()):
            pass


# ---- lazy and sync writes ----


async def test_lazy_change_is_written_by_the_sweep_not_the_unit() -> None:
    pid, rows = _one()
    registry, db, published, _clock = _registry(rows)

    async with registry.mutate(pid) as player:
        player.row.set_stat("current_dp", 5)
        player.emit(_event(pid))

    assert db.commits == 0
    assert published and published[0].event_type == "PlayerEnteredRoom"  # published once the unit succeeded
    assert await registry.flush_dirty() == 1
    assert db.commits == 1
    assert '"current_dp": 5' in str(_last_write(db)["stats_changes"])
    assert await registry.flush_dirty() == 0  # nothing left to write


async def test_inventory_change_commits_before_the_unit_returns() -> None:
    pid, rows = _one()
    registry, db, _events, _clock = _registry(rows)

    async with registry.mutate(pid) as player:
        player.inventory.set_carried([*player.inventory.carried, AMULET])

    assert db.commits == 1
    assert "Jade Amulet" in str(_last_write(db)["inventory_json"])
    assert await registry.flush_dirty() == 0  # the sync commit cleared the dirty flags


async def test_sync_flag_forces_a_lazy_change_to_commit() -> None:
    pid, rows = _one()
    registry, db, _events, _clock = _registry(rows)

    async with registry.mutate(pid, sync=True) as player:
        player.row.set_stat("current_dp", 7)

    assert db.commits == 1


async def test_failed_sync_commit_rolls_back_memory_and_drops_events() -> None:
    pid, rows = _one()
    registry, db, published, _clock = _registry(rows, FakeDatabase(fail_commits=1))

    with pytest.raises(RuntimeError, match="database unavailable"):
        async with registry.mutate(pid) as player:
            player.row.set_stat("current_dp", 3)
            player.inventory.set_carried([AMULET])
            player.emit(_event(pid))

    view = registry.peek(pid)
    assert view is not None
    assert [stack["item_id"] for stack in view.inventory.carried] == ["sling"]
    assert view.row.stats["current_dp"] == 20
    assert db.rollbacks == 1
    assert published == []
    assert await registry.flush_dirty() == 0  # the rolled-back change is not pending either


async def test_exception_in_the_block_rolls_back_without_writing() -> None:
    pid, rows = _one()
    registry, db, published, _clock = _registry(rows)

    with pytest.raises(ValueError, match="boom"):
        async with registry.mutate(pid) as player:
            player.inventory.set_carried([AMULET])
            player.emit(_event(pid))
            raise ValueError("boom")

    assert db.executed == []
    assert published == []
    view = registry.peek(pid)
    assert view is not None and view.inventory.carried[0]["item_id"] == "sling"


async def test_invalid_inventory_is_rejected_inside_the_command() -> None:
    pid, rows = _one()
    registry, db, _events, _clock = _registry(rows)

    with pytest.raises(InventorySchemaValidationError):
        async with registry.mutate(pid) as player:
            player.inventory.set_carried([{"item_id": "x"}])

    assert db.executed == []


# ---- locking and re-entrancy ----


async def test_units_on_one_player_are_serialized() -> None:
    pid, rows = _one()
    registry, _db, _events, _clock = _registry(rows)
    order: list[str] = []
    first_inside = asyncio.Event()
    release_first = asyncio.Event()

    async def first() -> None:
        async with registry.mutate(pid):
            order.append("first in")
            first_inside.set()
            _ = await release_first.wait()
            order.append("first out")

    async def second() -> None:
        _ = await first_inside.wait()
        async with registry.mutate(pid):
            order.append("second in")

    tasks = [asyncio.create_task(first()), asyncio.create_task(second())]
    _ = await first_inside.wait()
    await asyncio.sleep(0)
    release_first.set()
    _ = await asyncio.gather(*tasks)

    assert order == ["first in", "first out", "second in"]


async def test_nested_mutate_joins_the_open_unit_and_can_escalate_to_sync() -> None:
    pid, rows = _one()
    registry, db, published, _clock = _registry(rows)

    async with registry.mutate(pid) as outer:
        outer.row.set_stat("current_dp", 9)
        async with registry.mutate(pid, sync=True) as inner:
            assert inner is outer
            inner.emit(_event(pid))
        assert db.commits == 0  # only the outermost block commits

    assert db.commits == 1
    assert len(published) == 1


async def test_a_child_task_does_not_inherit_the_lock() -> None:
    """A task created inside a unit inherits the contextvar, but must wait for the lock, not join the unit."""
    pid, rows = _one()
    registry, _db, _events, _clock = _registry(rows)
    order: list[str] = []

    async def child() -> None:
        async with registry.mutate(pid):
            order.append("child")

    async with registry.mutate(pid):
        task = asyncio.create_task(child())
        await asyncio.sleep(0)
        order.append("parent")
    await task

    assert order == ["parent", "child"]


async def test_asking_for_another_player_mid_unit_is_refused() -> None:
    a, b = uuid.uuid4(), uuid.uuid4()
    registry, _db, _events, _clock = _registry({a: raw_row(a), b: raw_row(b)})

    async with registry.mutate(a):
        with pytest.raises(LockOrderError):
            async with registry.mutate(b):
                pass


async def test_mutate_many_commits_all_players_in_one_transaction() -> None:
    a, b = uuid.uuid4(), uuid.uuid4()
    registry, db, _events, _clock = _registry({a: raw_row(a), b: raw_row(b)})

    async with registry.mutate_many([b, a]) as (pb, pa):
        assert pb.player_id == b and pa.player_id == a
        pa.inventory.set_carried([])
        pb.inventory.set_carried([*pb.inventory.carried, AMULET])

    assert db.commits == 1
    assert len(db.executed) == 2


async def test_opposite_order_mutate_many_does_not_deadlock() -> None:
    a, b = uuid.uuid4(), uuid.uuid4()
    registry, _db, _events, _clock = _registry({a: raw_row(a), b: raw_row(b)})

    async def touch(ids: list[uuid.UUID]) -> None:
        async with registry.mutate_many(ids):
            await asyncio.sleep(0)

    _ = await asyncio.wait_for(asyncio.gather(touch([a, b]), touch([b, a])), timeout=1)


# ---- world containers ----


def _container_write(cid: uuid.UUID) -> PartWrite:
    """A container write that leaves a ``{"container": cid}`` row in the fake database's statement log."""

    async def write(session: DbSession) -> None:
        _ = await session.execute("container", {"container": cid})

    return write


async def test_a_container_write_commits_with_the_players_parts_in_one_transaction() -> None:
    pid, rows = _one()
    cid = uuid.uuid4()
    registry, db, _events, _clock = _registry(rows)

    async with registry.mutate(pid, containers=[cid]) as player:
        player.inventory.set_carried([])
        registry.write_container(cid, _container_write(cid))

    assert db.commits == 1
    assert "inventory_json" in (db.executed[0] or {})
    assert db.executed[-1] == {"container": cid}  # after the player's parts, before the one commit


async def test_a_container_write_alone_still_commits() -> None:
    pid, rows = _one()
    cid = uuid.uuid4()
    registry, db, _events, _clock = _registry(rows)

    async with registry.mutate(pid, containers=[cid]):
        registry.write_container(cid, _container_write(cid))

    assert db.commits == 1
    assert db.executed == [{"container": cid}]


async def test_a_failed_unit_never_applies_its_container_write() -> None:
    pid, rows = _one()
    cid = uuid.uuid4()
    registry, db, _events, _clock = _registry(rows)

    with pytest.raises(ValueError, match="boom"):
        async with registry.mutate(pid, containers=[cid]) as player:
            player.inventory.set_carried([])
            registry.write_container(cid, _container_write(cid))
            raise ValueError("boom")

    assert db.executed == []
    view = registry.peek(pid)
    assert view is not None and view.inventory.carried[0]["item_id"] == "sling"


async def test_a_failed_commit_rolls_back_the_player_and_the_container_together() -> None:
    pid, rows = _one()
    cid = uuid.uuid4()
    registry, db, _events, _clock = _registry(rows, FakeDatabase(fail_commits=1))

    with pytest.raises(RuntimeError, match="database unavailable"):
        async with registry.mutate(pid, containers=[cid]) as player:
            player.inventory.set_carried([])
            registry.write_container(cid, _container_write(cid))

    assert db.commits == 0 and db.rollbacks == 1
    view = registry.peek(pid)
    assert view is not None and view.inventory.carried[0]["item_id"] == "sling"


async def test_a_container_write_needs_the_container_held() -> None:
    pid, rows = _one()
    held, other = uuid.uuid4(), uuid.uuid4()
    registry, _db, _events, _clock = _registry(rows)

    with pytest.raises(LockOrderError):
        registry.write_container(held, _container_write(held))  # no unit at all
    async with registry.mutate(pid, containers=[held]):
        with pytest.raises(LockOrderError):
            registry.write_container(other, _container_write(other))
        with pytest.raises(LockOrderError):
            async with registry.mutate(pid, containers=[other]):  # taking a container lock mid-unit could deadlock
                pass
        async with registry.mutate(pid, containers=[held]):  # one it holds joins the open unit
            pass


async def test_a_new_rows_write_commits_with_the_unit_and_needs_no_container_lock() -> None:
    """A corpse is created in the death's unit: no lock (nothing can see it yet), but the same transaction."""
    pid, rows = _one()
    corpse = uuid.uuid4()
    registry, db, _events, _clock = _registry(rows)

    with pytest.raises(LockOrderError):
        registry.write_new(_container_write(corpse))  # no unit at all
    async with registry.mutate(pid) as player:
        player.inventory.set_carried([])
        registry.write_new(_container_write(corpse))

    assert db.commits == 1
    assert "inventory_json" in (db.executed[0] or {})
    assert db.executed[-1] == {"container": corpse}


async def test_a_failed_unit_never_creates_its_new_rows() -> None:
    pid, rows = _one()
    registry, db, _events, _clock = _registry(rows)

    with pytest.raises(ValueError, match="boom"):
        async with registry.mutate(pid):
            registry.write_new(_container_write(uuid.uuid4()))
            raise ValueError("boom")

    assert db.executed == []


async def test_two_players_on_one_container_are_serialized() -> None:
    """Two players looting one corpse: the second waits for the first's commit, so it reads what that wrote."""
    a, b = uuid.uuid4(), uuid.uuid4()
    cid = uuid.uuid4()
    registry, _db, _events, _clock = _registry({a: raw_row(a), b: raw_row(b)})
    order: list[str] = []
    a_inside = asyncio.Event()
    release_a = asyncio.Event()

    async def first() -> None:
        async with registry.mutate(a, containers=[cid]):
            order.append("a in")
            a_inside.set()
            _ = await release_a.wait()
            order.append("a out")

    async def second() -> None:
        _ = await a_inside.wait()
        async with registry.mutate(b, containers=[cid]):
            order.append("b in")

    tasks = [asyncio.create_task(first()), asyncio.create_task(second())]
    _ = await a_inside.wait()
    await asyncio.sleep(0)
    release_a.set()
    _ = await asyncio.gather(*tasks)

    assert order == ["a in", "a out", "b in"]


async def test_opposite_container_orders_do_not_deadlock() -> None:
    a, b = uuid.uuid4(), uuid.uuid4()
    c1, c2 = uuid.uuid4(), uuid.uuid4()
    registry, _db, _events, _clock = _registry({a: raw_row(a), b: raw_row(b)})

    async def touch(pid: uuid.UUID, containers: list[uuid.UUID]) -> None:
        async with registry.mutate(pid, containers=containers):
            await asyncio.sleep(0)

    _ = await asyncio.wait_for(asyncio.gather(touch(a, [c1, c2]), touch(b, [c2, c1])), timeout=1)


# ---- the lost update ADR-029 removes ----


async def test_a_tick_and_a_pickup_interleaved_keep_both_changes() -> None:
    """The 2026-10-26 e2e failure: a heal tick saved a stale copy 2 ms after a pickup, wiping the amulet."""
    pid, rows = _one()
    registry, db, _events, _clock = _registry(rows)
    tick_has_read = asyncio.Event()

    async def heal_tick() -> None:
        async with registry.mutate(pid) as player:
            dp = int(str(player.row.stats["current_dp"]))
            tick_has_read.set()
            await asyncio.sleep(0)  # the heal's own await, where the pickup used to slip in
            player.row.set_stat("current_dp", dp + 5)

    async def pickup() -> None:
        _ = await tick_has_read.wait()
        async with registry.mutate(pid) as player:
            player.inventory.set_carried([*player.inventory.carried, AMULET])

    _ = await asyncio.gather(heal_tick(), pickup())
    _ = await registry.flush_dirty()

    # The two parts write separately, each its own columns: neither write carries a stale copy of the other's.
    writes = [params for params in db.executed if params is not None]
    assert any("Jade Amulet" in str(params.get("inventory_json")) for params in writes)
    assert any('"current_dp": 25' in str(params.get("stats_changes")) for params in writes)
    assert all("stats_changes" not in params for params in writes if "inventory_json" in params)


# ---- the sweep ----


async def test_a_flush_that_fails_because_the_player_is_gone_drops_the_entry() -> None:
    """A row deleted behind the registry's back can never be written: no retries, no alert, no ghost entry."""
    pid, rows = _one()
    registry, db, _events, clock = _registry(rows, FakeDatabase(fail_commits=99, row=raw_row(pid)))
    async with registry.mutate(pid) as player:
        player.row.set_stat("current_dp", 4)
    db.row = None  # the player is deleted before the sweep writes

    with patch("server.game.player_registry.registry.track_exception") as alert:
        assert await registry.flush_dirty() == 0
        clock.now += 1_000.0
        assert await registry.flush_dirty() == 0

    alert.assert_not_called()
    assert not registry.is_loaded(pid)


async def test_a_flush_that_fails_when_the_existence_check_also_fails_keeps_retrying() -> None:
    """If the database cannot even say whether the player exists, nothing is evicted."""
    pid, rows = _one()
    registry, db, _events, _clock = _registry(rows, FakeDatabase(fail_commits=99, row=raw_row(pid)))
    async with registry.mutate(pid) as player:
        player.row.set_stat("current_dp", 4)

    with patch(
        "server.game.player_registry.registry.fetch_player_row", side_effect=RuntimeError("database unavailable")
    ):
        assert await registry.flush_dirty() == 0

    assert registry.is_loaded(pid)
    assert db.fail_commits == 98  # the write was attempted once and stays dirty for the retry


async def test_failed_lazy_flush_stays_dirty_backs_off_and_alerts() -> None:
    pid, rows = _one()
    registry, db, _events, clock = _registry(
        rows,
        FakeDatabase(fail_commits=2, row=raw_row(pid)),  # the player exists; only the write fails
        RegistrySettings(failure_alert_after=2, retry_base_seconds=2.0),
    )
    async with registry.mutate(pid) as player:
        player.row.set_stat("current_dp", 4)

    with patch("server.game.player_registry.registry.track_exception") as alert:
        assert await registry.flush_dirty() == 0
        assert await registry.flush_dirty() == 0  # backing off: not due yet
        clock.now += 2.0
        assert await registry.flush_dirty() == 0  # second failure: alert
        alert.assert_called_once()
        clock.now += 4.0
        assert await registry.flush_dirty() == 1

    assert '"current_dp": 4' in str(_last_write(db)["stats_changes"])


async def test_schedule_sweep_skips_while_one_is_running() -> None:
    pid, rows = _one()
    registry, _db, _events, _clock = _registry(rows)
    async with registry.mutate(pid) as player:
        player.row.set_stat("current_dp", 4)

    registry.schedule_sweep()
    first = registry._sweep_task  # pyright: ignore[reportPrivateUsage]  # Reason: TEST_DOUBLE - asserting the skip-if-running rule # Appropriate because: the running task is the only observable of a skipped sweep
    registry.schedule_sweep()
    assert registry._sweep_task is first  # pyright: ignore[reportPrivateUsage]  # Reason: TEST_DOUBLE - as above # Appropriate because: the running task is the only observable of a skipped sweep
    await asyncio.sleep(0.01)
    assert first is not None and first.done()


async def test_flush_concurrency_is_bounded() -> None:
    ids = [uuid.uuid4() for _ in range(5)]
    in_flight = 0
    peak = 0
    registry, _db, _events, _clock = _registry(
        {pid: raw_row(pid) for pid in ids}, settings=RegistrySettings(flush_concurrency=2)
    )
    for pid in ids:
        async with registry.mutate(pid) as player:
            player.row.set_stat("current_dp", 1)

    async def slow_write(_self: PlayerRegistry, _writes: object) -> None:
        nonlocal in_flight, peak
        in_flight += 1
        peak = max(peak, in_flight)
        await asyncio.sleep(0.01)
        in_flight -= 1

    with patch.object(PlayerRegistry, "_write", new=slow_write):
        assert await registry.flush_dirty() == 5

    assert peak == 2


async def test_close_writes_everything_ignoring_backoff() -> None:
    pid, rows = _one()
    registry, db, _events, _clock = _registry(rows, FakeDatabase(fail_commits=1, row=raw_row(pid)))
    async with registry.mutate(pid) as player:
        player.row.set_stat("current_dp", 2)
    _ = await registry.flush_dirty()  # fails, backs off

    assert await registry.close() == 1
    assert db.commits == 1


# ---- eviction ----


async def test_idle_unpinned_clean_players_are_evicted_after_the_ttl() -> None:
    pid, rows = _one()
    registry, _db, _events, clock = _registry(rows, settings=RegistrySettings(idle_ttl_seconds=60.0))
    _ = await registry.get(pid)

    clock.now += 59.0
    _ = await registry.flush_dirty()
    assert registry.is_loaded(pid)
    clock.now += 2.0
    _ = await registry.flush_dirty()
    assert not registry.is_loaded(pid)


async def test_with_no_idle_ttl_each_unit_reads_what_another_writer_changed() -> None:
    """The 4a e2e duplication: a legacy writer changed the row between two units, and a cached copy wrote it back.

    With no idle TTL (the setting until every writer goes through the registry) the next unit reloads the row.
    """
    pid, rows = _one()
    registry, _db, _events, _clock = _registry(rows, settings=RegistrySettings(idle_ttl_seconds=0.0))
    async with registry.mutate(pid) as player:
        assert [stack["item_id"] for stack in player.inventory.carried] == ["sling"]
    assert not registry.is_loaded(pid)

    rows[pid] = raw_row(pid, inventory="[]")  # e.g. a legacy `put` moved the sling into a chest
    async with registry.mutate(pid) as player:
        assert list(player.inventory.carried) == []
    assert (await registry.get(pid)) is not None and not registry.is_loaded(pid)


async def test_an_idle_ttl_keeps_the_cached_copy_between_units() -> None:
    """With an idle TTL the aggregate is the authority between units: that is only safe once nothing else writes."""
    pid, rows = _one()
    registry, _db, _events, _clock = _registry(rows, settings=RegistrySettings(idle_ttl_seconds=60.0))
    async with registry.mutate(pid):
        pass

    rows[pid] = raw_row(pid, inventory="[]")
    async with registry.mutate(pid) as player:
        assert [stack["item_id"] for stack in player.inventory.carried] == ["sling"]


async def test_pinned_and_dirty_players_are_never_evicted() -> None:
    pinned, dirty = uuid.uuid4(), uuid.uuid4()
    online: set[uuid.UUID] = {pinned}
    registry, _db, _events, clock = _registry(
        {pinned: raw_row(pinned), dirty: raw_row(dirty)},
        FakeDatabase(fail_commits=99, row=raw_row(dirty)),
        RegistrySettings(idle_ttl_seconds=1.0),
        online=online,
    )
    _ = await registry.get(pinned)
    async with registry.mutate(dirty) as player:
        player.row.set_stat("current_dp", 1)

    clock.now += 10_000.0
    _ = await registry.flush_dirty()  # the dirty player's flush fails, so it stays dirty

    assert registry.is_loaded(pinned)
    assert registry.is_loaded(dirty)


async def test_a_player_who_goes_offline_keeps_the_idle_ttl_from_when_they_left() -> None:
    """The grace period ends: the player leaves the online roster and is evictable one idle TTL later, not at once."""
    pid, rows = _one()
    online: set[uuid.UUID] = {pid}
    registry, _db, _events, clock = _registry(rows, settings=RegistrySettings(idle_ttl_seconds=60.0), online=online)
    _ = await registry.get(pid)

    clock.now += 10_000.0  # a long session with no unit of work
    _ = await registry.flush_dirty()
    online.clear()
    clock.now += 59.0
    _ = await registry.flush_dirty()
    assert registry.is_loaded(pid)

    clock.now += 2.0
    _ = await registry.flush_dirty()
    assert not registry.is_loaded(pid)


async def test_an_online_player_stays_loaded_even_with_no_idle_ttl() -> None:
    pid, rows = _one()
    registry, _db, _events, _clock = _registry(rows, settings=RegistrySettings(idle_ttl_seconds=0.0), online={pid})

    async with registry.mutate(pid):
        pass

    assert registry.is_loaded(pid)


async def test_deleting_writes_what_is_pending_before_the_delete_and_then_forgets_the_player() -> None:
    pid, rows = _one()
    registry, db, _events, _clock = _registry(rows, online={pid})
    async with registry.mutate(pid) as player:
        player.row.set_stat("current_dp", 1)

    async with registry.deleting(pid):
        assert db.commits == 1  # flushed before the caller deletes the row
        assert registry.is_loaded(pid)

    assert not registry.is_loaded(pid)


async def test_no_unit_runs_on_a_player_while_they_are_being_deleted() -> None:
    pid, rows = _one()
    registry, _db, _events, _clock = _registry(rows)
    ran: list[str] = []

    async def late_unit() -> None:
        with pytest.raises(PlayerNotFoundError):
            async with registry.mutate(pid):
                ran.append("unit")

    async with registry.deleting(pid):
        waiting = asyncio.create_task(late_unit())
        await asyncio.sleep(0)
        assert not waiting.done()
        del rows[pid]  # the delete
    await waiting

    assert not ran
    assert not registry.is_loaded(pid)


async def test_a_failed_flush_stops_the_delete_and_keeps_the_pending_change() -> None:
    pid, rows = _one()
    db = FakeDatabase(fail_commits=1)
    registry, db, _events, _clock = _registry(rows, db, online={pid})
    async with registry.mutate(pid) as player:
        player.row.set_stat("current_dp", 1)

    with pytest.raises(RuntimeError):
        async with registry.deleting(pid):
            pytest.fail("the delete must not run")

    assert await registry.flush_dirty() == 1  # still dirty, so a later flush writes it


# ---- lookup by name ----


async def test_a_name_is_resolved_by_the_database_without_regard_to_case() -> None:
    pid = uuid.uuid4()
    db = FakeDatabase(row={"player_id": str(pid)})
    registry, _db, _events, _clock = _registry({pid: raw_row(pid)}, db)

    assert await registry.find_id_by_name("seeker") == pid
    assert db.statements == [FIND_PLAYER_ID_BY_NAME_SQL]
    assert db.executed == [{"name": "seeker"}]


@pytest.mark.parametrize("row", [None, {"player_id": None}])
async def test_a_name_nobody_has_resolves_to_nothing(row: Mapping[str, object] | None) -> None:
    registry, _db, _events, _clock = _registry({}, FakeDatabase(row=row))

    assert await registry.find_id_by_name("Nobody") is None
    assert await registry.get_by_name("Nobody") is None


async def test_get_by_name_loads_the_player_the_name_resolves_to() -> None:
    pid = uuid.uuid4()
    registry, _db, _events, _clock = _registry(
        {pid: raw_row(pid, name="Seeker")}, FakeDatabase(row={"player_id": str(pid)})
    )

    view = await registry.get_by_name("Seeker")

    assert view is not None and view.row.name == "Seeker"
    assert registry.is_loaded(pid)  # the idle TTL keeps it
