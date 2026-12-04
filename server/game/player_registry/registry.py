"""
PlayerRegistry: the one place player state is read, changed and written (ADR-029).

- ``peek(pid)`` returns the live aggregate as a read-only PlayerView, or None if it is not loaded. It takes no lock
  and never awaits. ``get(pid)`` loads it first if needed.
- ``mutate(pid)`` / ``mutate_many(pids)`` run a unit of work under each player's ``asyncio.Lock`` (taken in sorted id
  order). A nested ``mutate`` of a player the current task already holds joins the open unit; asking for a player it
  does not hold raises LockOrderError, since taking a second lock mid-unit could deadlock.
- ``containers=[cid, ...]`` also takes those world containers' locks, after the players' (sorted), so a unit can move
  items between its players and the containers. ``write_container(cid, write)`` commits a container's write in the
  unit's transaction, with its players' parts. ``write_new(write)`` does the same for rows the write itself creates
  (a corpse): nothing can see them before the unit commits, so they need no lock.
- On a successful exit, a unit that needs it (``sync=True``, a sync part changed, or a container write) commits every
  dirty part of its players, and its container writes, in one transaction before returning; on failure everything
  rolls back and the error propagates. Otherwise the changes stay dirty for the lazy sweep. Queued events are
  published only after a successful unit.
- ``schedule_sweep()`` (driven by the tick loop) writes dirty players in the background, at most ``flush_concurrency``
  at a time, and then evicts idle unpinned players. ``close()`` writes everything at shutdown.
- A player is pinned while ``pinned()`` includes them (online, disconnect grace included): never evicted, and the
  idle TTL starts when they leave. ``deleting(pid)`` wraps a character delete.
"""

from __future__ import annotations

import asyncio
import time
import uuid
from collections.abc import AsyncGenerator, Awaitable, Callable, Collection, Iterable, Sequence
from contextlib import AbstractAsyncContextManager, asynccontextmanager
from contextvars import ContextVar
from dataclasses import dataclass, field

from ...events.event_types import BaseEvent
from ...monitoring.exception_tracker import track_exception
from ...structured_logging.enhanced_logging_config import get_logger
from .aggregate import PlayerAggregate, PlayerView
from .part import DbSession, PartWrite
from .player_cooldowns import LOAD_CORRUPTION_COOLDOWNS_SQL, REPLACE_CORRUPTION_COOLDOWNS_SQL, PlayerCooldownsPart
from .player_effects import PlayerEffectsPart
from .player_exposure import PlayerExposurePart
from .player_inventory import PlayerInventoryPart
from .player_lucidity import LOAD_LUCIDITY_SQL, LucidityData, PlayerLucidityPart
from .player_quests import LIST_QUEST_INSTANCES_SQL, PlayerQuestsPart
from .player_row import PlayerRowData, PlayerRowPart, fetch_player_id_by_name, fetch_player_row

logger = get_logger(__name__)

SessionFactory = Callable[[], AbstractAsyncContextManager[DbSession]]
AggregateLoader = Callable[[DbSession, uuid.UUID], Awaitable[PlayerAggregate | None]]
EventPublisher = Callable[[BaseEvent], None]
PinnedPlayers = Callable[[], Collection[uuid.UUID]]


class PlayerNotFoundError(LookupError):
    """There is no player with this id."""


class LockOrderError(RuntimeError):
    """A unit of work asked for a player it does not hold; open one unit with every player instead."""


async def load_player_aggregate(session: DbSession, player_id: uuid.UUID) -> PlayerAggregate | None:
    """The default loader: every part of one player, read in one session (row and inventory share one row)."""
    row = await fetch_player_row(session, player_id)
    if row is None:
        return None
    quest_rows = await session.execute(LIST_QUEST_INSTANCES_SQL, {"id": str(player_id)})
    quests = PlayerQuestsPart.from_rows(player_id, quest_rows.mappings().all())
    state = (await session.execute(LOAD_LUCIDITY_SQL, {"id": str(player_id)})).mappings().first() or {}
    corruption = (await session.execute(LOAD_CORRUPTION_COOLDOWNS_SQL, {"id": str(player_id)})).mappings().first() or {}
    return PlayerAggregate(
        PlayerRowPart(PlayerRowData.from_row(row)),
        PlayerInventoryPart.from_row(row),
        quests,
        PlayerLucidityPart(player_id, LucidityData.from_row(state)),
        PlayerCooldownsPart.from_json(player_id, state.get("cooldowns")),
        PlayerExposurePart.from_json(player_id, state.get("exposures")),
        PlayerCooldownsPart.from_json(
            player_id, corruption.get("cooldowns"), write_sql=REPLACE_CORRUPTION_COOLDOWNS_SQL
        ),
        PlayerEffectsPart.from_json(player_id, state.get("effects")),
    )


@dataclass(slots=True)
class RegistrySettings:
    """Tuning, normally from GameConfig (ADR-029 §3.4)."""

    idle_ttl_seconds: float = 60.0
    flush_concurrency: int = 4
    failure_alert_after: int = 5
    retry_base_seconds: float = 2.0
    retry_max_seconds: float = 60.0


@dataclass(slots=True)
class _Entry:
    aggregate: PlayerAggregate
    last_used: float
    failures: int = 0
    retry_at: float = 0.0


@dataclass(slots=True)
class _Unit:
    """An open unit of work: the task that owns it and the players it holds."""

    owner: asyncio.Task[object] | None
    aggregates: dict[uuid.UUID, PlayerAggregate] = field(default_factory=dict)
    containers: frozenset[uuid.UUID] = frozenset()
    container_writes: list[PartWrite] = field(default_factory=list)
    sync: bool = False


# The unit the current task holds. Child tasks inherit this, so the owner check in _held_unit matters.
_current_unit: ContextVar[_Unit | None] = ContextVar("player_registry_unit", default=None)


def _nobody() -> Collection[uuid.UUID]:
    return ()


def _held_unit() -> _Unit | None:
    unit = _current_unit.get()
    return unit if unit is not None and unit.owner is asyncio.current_task() else None


class PlayerRegistry:  # pylint: disable=too-many-instance-attributes  # Reason: one coordinator owning entries, locks, settings and the sweep task
    """Owns one PlayerAggregate per player that is touched (ADR-029 §3.1)."""

    _session_factory: SessionFactory
    _loader: AggregateLoader
    _publish: EventPublisher | None
    _clock: Callable[[], float]
    _settings: RegistrySettings
    _pinned: PinnedPlayers
    _entries: dict[uuid.UUID, _Entry]
    # shortcut: one Lock per player (and per world container) ever touched, never deleted (deleting one while a waiter
    # holds it would let two tasks hold "the" lock); upgrade to refcounted locks if the number of distinct ids gets large.
    _locks: dict[uuid.UUID, asyncio.Lock]
    _container_locks: dict[uuid.UUID, asyncio.Lock]
    _sweep_task: asyncio.Task[int] | None

    def __init__(
        self,
        session_factory: SessionFactory,
        *,
        loader: AggregateLoader = load_player_aggregate,
        publish: EventPublisher | None = None,
        settings: RegistrySettings | None = None,
        clock: Callable[[], float] = time.monotonic,
        pinned: PinnedPlayers = _nobody,
    ) -> None:
        self._session_factory = session_factory
        self._loader = loader
        self._publish = publish
        self._settings = settings or RegistrySettings()
        self._clock = clock
        self._pinned = pinned
        self._entries = {}
        self._locks = {}
        self._container_locks = {}
        self._sweep_task = None

    # ---- reads ----

    def peek(self, player_id: uuid.UUID) -> PlayerView | None:
        """The loaded player, read-only, or None if not loaded. Never awaits."""
        entry = self._entries.get(player_id)
        return entry.aggregate if entry is not None else None

    async def get(self, player_id: uuid.UUID) -> PlayerView | None:
        """The player, loaded first if needed, read-only; None if there is no such player."""
        if player_id in self._entries:
            return self._entries[player_id].aggregate
        if _held_unit() is not None:
            raise LockOrderError("get() of an unloaded player inside a unit of work")
        async with self._lock(player_id):
            view = await self._load_if_needed(player_id)
        if self._settings.idle_ttl_seconds <= 0:
            self._evict_now([player_id])
        return view

    async def find_id_by_name(self, name: str) -> uuid.UUID | None:
        """The id of the active (not deleted) character called ``name``, matched without regard to case, or None."""
        async with self._session_factory() as session:
            return await fetch_player_id_by_name(session, name)

    async def get_by_name(self, name: str) -> PlayerView | None:
        """The active character called ``name``, loaded first if needed, read-only; None if there is none."""
        player_id = await self.find_id_by_name(name)
        return await self.get(player_id) if player_id is not None else None

    def is_loaded(self, player_id: uuid.UUID) -> bool:
        """True if the player's aggregate is in memory."""
        return player_id in self._entries

    # ---- writes ----

    @asynccontextmanager
    async def mutate(
        self, player_id: uuid.UUID, *, sync: bool = False, containers: Sequence[uuid.UUID] = ()
    ) -> AsyncGenerator[PlayerAggregate]:
        """A unit of work on one player. Raises PlayerNotFoundError if there is no such player."""
        async with self.mutate_many([player_id], sync=sync, containers=containers) as aggregates:  # pylint: disable=contextmanager-generator-missing-cleanup  # Reason: @asynccontextmanager always drives this generator to completion; pylint cannot see through the wrapper
            yield aggregates[0]

    @asynccontextmanager
    async def mutate_many(
        self, player_ids: Sequence[uuid.UUID], *, sync: bool = False, containers: Sequence[uuid.UUID] = ()
    ) -> AsyncGenerator[list[PlayerAggregate]]:
        """A unit of work on several players at once, in one transaction if it commits synchronously.

        ``containers`` are the world containers the unit may write (see ``write_container``). The aggregates are
        returned in the order the ids were given.
        """
        held = _held_unit()
        if held is not None:
            missing = [pid for pid in player_ids if pid not in held.aggregates]
            if missing:
                raise LockOrderError(f"unit of work does not hold players {missing}")
            missing = [cid for cid in containers if cid not in held.containers]
            if missing:
                raise LockOrderError(f"unit of work does not hold containers {missing}")
            held.sync = held.sync or sync
            yield [held.aggregates[pid] for pid in player_ids]
            return
        async with self._open_unit(player_ids, sync, containers) as unit:  # pylint: disable=contextmanager-generator-missing-cleanup  # Reason: @asynccontextmanager always drives this generator to completion; pylint cannot see through the wrapper
            yield [unit.aggregates[pid] for pid in player_ids]

    def write_container(self, container_id: uuid.UUID, write: PartWrite) -> None:
        """Commit ``write`` (of a world container the current unit holds) in the unit's transaction, with its players.

        The unit commits before it returns. If anything in it fails, the write is never applied.
        """
        unit = _held_unit()
        if unit is None or container_id not in unit.containers:
            raise LockOrderError(f"unit of work does not hold container {container_id}")
        unit.container_writes.append(write)
        unit.sync = True

    def write_new(self, write: PartWrite) -> None:
        """Commit ``write``, which only creates rows (a new corpse container), in the current unit's transaction.

        Rows that do not exist until the unit commits cannot be seen by any other unit, so they take no lock.
        """
        unit = _held_unit()
        if unit is None:
            raise LockOrderError("write_new needs an open unit of work")
        unit.container_writes.append(write)
        unit.sync = True

    @asynccontextmanager
    async def _open_unit(
        self, player_ids: Sequence[uuid.UUID], sync: bool, containers: Sequence[uuid.UUID]
    ) -> AsyncGenerator[_Unit]:
        """Lock (sorted ids), load, checkpoint; after the caller's block, commit if needed or roll back."""
        unit = _Unit(owner=asyncio.current_task(), sync=sync, containers=frozenset(containers))
        pids = sorted(set(player_ids))
        acquired: list[asyncio.Lock] = []
        events: list[BaseEvent] = []
        try:
            await self._lock_and_load(pids, unit, acquired)
            aggregates = list(unit.aggregates.values())
            for aggregate in aggregates:
                aggregate.begin()
            token = _current_unit.set(unit)
            try:
                try:
                    yield unit
                    await self._commit_if_needed(unit, aggregates)
                except BaseException:
                    for aggregate in aggregates:
                        aggregate.rollback()
                    raise
                for aggregate in aggregates:
                    events.extend(aggregate.end())
                now = self._clock()
                for pid in pids:
                    self._entries[pid].last_used = now
            finally:
                _current_unit.reset(token)
        finally:
            for lock in reversed(acquired):
                lock.release()
            if self._settings.idle_ttl_seconds <= 0:
                self._evict_now(pids)
        self._publish_all(events)

    def _evict_now(self, player_ids: Sequence[uuid.UUID]) -> None:
        """With no idle TTL, drop each unpinned, clean player as its unit ends, so the next unit reads it fresh."""
        cutoff = self._clock()
        for pid in player_ids:
            entry = self._entries.get(pid)
            if entry is not None and self._evictable(pid, entry, cutoff):
                del self._entries[pid]

    async def _lock_and_load(self, pids: Sequence[uuid.UUID], unit: _Unit, acquired: list[asyncio.Lock]) -> None:
        """Take each player's lock in the given (sorted) order, recording it in ``acquired``, then load them."""
        for pid in pids:
            lock = self._lock(pid)
            _ = await lock.acquire()
            acquired.append(lock)
        for pid in pids:
            aggregate = await self._load_if_needed(pid)
            if aggregate is None:
                raise PlayerNotFoundError(str(pid))
            unit.aggregates[pid] = aggregate
        # World containers always after players, each set sorted: two units can then never wait on each other.
        for cid in sorted(unit.containers):
            lock = self._container_lock(cid)
            _ = await lock.acquire()
            acquired.append(lock)

    async def _commit_if_needed(self, unit: _Unit, aggregates: Sequence[PlayerAggregate]) -> None:
        """Commit every dirty part of the unit's players, and its container writes, in one transaction, if the unit
        is synchronous."""
        if not (unit.sync or any(aggregate.sync_required for aggregate in aggregates)):
            return
        writes = [write for aggregate in aggregates for _part, write in aggregate.take_writes()]
        writes.extend(unit.container_writes)
        if writes:
            await self._write(writes)

    def _lock(self, player_id: uuid.UUID) -> asyncio.Lock:
        lock = self._locks.get(player_id)
        if lock is None:
            lock = self._locks[player_id] = asyncio.Lock()
        return lock

    def _container_lock(self, container_id: uuid.UUID) -> asyncio.Lock:
        lock = self._container_locks.get(container_id)
        if lock is None:
            lock = self._container_locks[container_id] = asyncio.Lock()
        return lock

    async def _load_if_needed(self, player_id: uuid.UUID) -> PlayerAggregate | None:
        """Load the player (caller holds the player's lock)."""
        entry = self._entries.get(player_id)
        if entry is not None:
            entry.last_used = self._clock()
            return entry.aggregate
        async with self._session_factory() as session:
            aggregate = await self._loader(session, player_id)
        if aggregate is not None:
            self._entries[player_id] = _Entry(aggregate=aggregate, last_used=self._clock())
        return aggregate

    def _publish_all(self, events: Iterable[BaseEvent]) -> None:
        if self._publish is None:
            return
        for event in events:
            self._publish(event)

    async def _write(self, writes: Sequence[PartWrite]) -> None:
        """Apply captured writes in one transaction."""
        async with self._session_factory() as session:
            try:
                for write in writes:
                    await write(session)
                await session.commit()
            except BaseException:
                await session.rollback()
                raise

    # ---- lifecycle ----

    @asynccontextmanager
    async def deleting(self, player_id: uuid.UUID) -> AsyncGenerator[None]:
        """Hold the player while the caller deletes the character, then drop it from memory, pinned or not.

        Pending changes are written first (a failure there stops the delete), and no unit or sweep can run in between.
        """
        if _held_unit() is not None:
            raise LockOrderError("deleting() inside a unit of work")
        async with self._lock(player_id):
            entry = self._entries.get(player_id)
            if entry is not None:
                _ = await self._write_pending(entry)
            try:
                yield
            finally:
                # Dropped even if the delete failed: nothing is pending, and the next unit reads what happened.
                _ = self._entries.pop(player_id, None)

    def schedule_sweep(self) -> None:
        """Start a background lazy flush, unless one is still running."""
        if self._sweep_task is not None and not self._sweep_task.done():
            return
        self._sweep_task = asyncio.create_task(self.flush_dirty(), name="player_registry_sweep")

    async def flush_dirty(self) -> int:
        """Write every dirty player that is due, then evict idle ones. Returns how many players were written."""
        now = self._clock()
        due = [pid for pid, entry in self._entries.items() if entry.aggregate.dirty and entry.retry_at <= now]
        written = await self._flush_players(due)
        self._evict_idle()
        return written

    async def close(self) -> int:
        """Shutdown: stop the sweep and write every dirty player, ignoring retry backoff."""
        if self._sweep_task is not None and not self._sweep_task.done():
            _ = await asyncio.gather(self._sweep_task, return_exceptions=True)
        dirty = [pid for pid, entry in self._entries.items() if entry.aggregate.dirty]
        return await self._flush_players(dirty)

    async def _flush_players(self, player_ids: Sequence[uuid.UUID]) -> int:
        limit = asyncio.Semaphore(max(1, self._settings.flush_concurrency))

        async def flush(pid: uuid.UUID) -> bool:
            async with limit:
                return await self._flush_one(pid)

        results = await asyncio.gather(*(flush(pid) for pid in player_ids))
        return sum(results)

    async def _flush_one(self, player_id: uuid.UUID) -> bool:
        """Write one player's dirty parts. The write happens under the player's lock: written after release, an
        older captured state could land after a newer sync commit and revert it (the lost update ADR-029 removes)."""
        async with self._lock(player_id):
            entry = self._entries.get(player_id)
            if entry is None:
                return False
            try:
                if not await self._write_pending(entry):
                    return False
            except Exception as error:  # pylint: disable=broad-exception-caught  # Reason: a failed lazy flush must not kill the sweep; the player stays dirty and is retried
                if await self._row_is_gone(player_id):
                    self._drop_gone_player(player_id)
                else:
                    self._record_failure(entry, error)
                return False
            entry.failures = 0
            entry.retry_at = 0.0
            return True

    async def _write_pending(self, entry: _Entry) -> bool:
        """Write the player's dirty parts (caller holds the lock); False if none were. On failure they stay dirty."""
        writes = entry.aggregate.take_writes()
        if not writes:
            return False
        try:
            await self._write([write for _part, write in writes])
        except BaseException:
            for part, _write in writes:
                part.write_failed()
            raise
        return True

    async def _row_is_gone(self, player_id: uuid.UUID) -> bool:
        """True only when the database confirms there is no such player; any error checking means "not sure"."""
        try:
            async with self._session_factory() as session:
                return await fetch_player_row(session, player_id) is None
        except Exception:  # pylint: disable=broad-exception-caught  # Reason: the check is best effort; on doubt the normal retry stays in force
            return False

    def _drop_gone_player(self, player_id: uuid.UUID) -> None:
        """A player deleted behind the registry's back cannot be written: its dirty parts would fail forever."""
        _ = self._entries.pop(player_id, None)
        logger.warning("Player row is gone; dropped its unwritten registry entry", player_id=str(player_id))

    def _record_failure(self, entry: _Entry, error: Exception) -> None:
        entry.failures += 1
        delay = min(self._settings.retry_base_seconds * (1 << (entry.failures - 1)), self._settings.retry_max_seconds)
        entry.retry_at = self._clock() + delay
        logger.warning(
            "Player flush failed; will retry",
            player_id=str(entry.aggregate.player_id),
            failures=entry.failures,
            retry_in_seconds=delay,
            error=str(error),
        )
        if entry.failures == self._settings.failure_alert_after:
            _ = track_exception(
                error,
                {
                    "severity": "error",
                    "handled": True,
                    "context": {"player_id": str(entry.aggregate.player_id), "failures": entry.failures},
                    "metadata": {"component": "player_registry_flush"},
                },
            )

    def _evict_idle(self) -> None:
        now = self._clock()
        pinned = self._pinned()
        for pid, entry in self._entries.items():
            if pid in pinned:
                entry.last_used = now  # the idle TTL counts from when the player stops being pinned
        cutoff = now - self._settings.idle_ttl_seconds
        for pid in [pid for pid, entry in self._entries.items() if self._evictable(pid, entry, cutoff)]:
            del self._entries[pid]

    def _evictable(self, player_id: uuid.UUID, entry: _Entry, cutoff: float) -> bool:
        lock = self._locks.get(player_id)
        return (
            player_id not in self._pinned()
            and not entry.aggregate.dirty
            and not (lock is not None and lock.locked())
            and entry.last_used <= cutoff
        )
