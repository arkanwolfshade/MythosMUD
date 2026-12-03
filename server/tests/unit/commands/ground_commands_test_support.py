"""Typed fakes for the /ground tests (#713): recording notifier, named characters, lucidity service.

Small hand-written fakes with real methods, shared by `test_ground_channel.py` and
`test_ground_command_registry.py`, so the tests read real attributes instead of chains of MagicMock.
"""

from __future__ import annotations

import uuid
from collections.abc import AsyncGenerator, Mapping
from contextlib import asynccontextmanager
from dataclasses import dataclass, field
from types import SimpleNamespace

from server.commands.ground_channel import GroundChannel
from server.game.player_registry import DbSession, PlayerAggregate, PlayerRegistry
from server.game.player_registry.player_row import FIND_PLAYER_ID_BY_NAME_SQL
from server.services.lucidity_helpers import PlayerGoneError
from server.tests.fixtures.shared.player_registry import aggregate, raw_row


@dataclass
class SentRescueEvent:
    """One rescue_update the code under test tried to send."""

    player_id: uuid.UUID | str
    status: str
    role: str | None
    eta_seconds: float | None
    message: str | None


class RescueEventRecorder:
    """Satisfies `ground_channel.RescueNotifier`: records every event instead of dispatching it."""

    def __init__(self) -> None:
        self.sent: list[SentRescueEvent] = []

    async def __call__(  # noqa: PLR0913  # Reason: mirrors send_rescue_update_event's keyword surface
        self,
        player_id: uuid.UUID | str,
        *,
        status: str,
        role: str | None = None,
        current_lcd: int | None = None,  # noqa: ARG002  # Reason: accepted to match send_rescue_update_event
        rescuer_name: str | None = None,  # noqa: ARG002  # Reason: accepted to match send_rescue_update_event
        target_name: str | None = None,  # noqa: ARG002  # Reason: accepted to match send_rescue_update_event
        message: str | None = None,
        progress: float | None = None,  # noqa: ARG002  # Reason: accepted to match send_rescue_update_event
        eta_seconds: float | None = None,
    ) -> None:
        self.sent.append(SentRescueEvent(player_id, status, role, eta_seconds, message))

    def with_status(self, status: str) -> list[SentRescueEvent]:
        """Events sent with the given status, in send order."""
        return [e for e in self.sent if e.status == status]

    def status_roles(self) -> set[tuple[str, str | None]]:
        """(status, role) pairs sent so far."""
        return {(e.status, e.role) for e in self.sent}


class FakeConnectionManager:
    """The connection-manager attributes the ground channel reads and writes."""

    def __init__(self) -> None:
        self.grounding_channels: dict[uuid.UUID, GroundChannel] = {}
        self.grounding_by_rescuer: dict[uuid.UUID, uuid.UUID] = {}
        self.resting_players: dict[uuid.UUID, object] = {}


class _Rows:
    def __init__(self, row: Mapping[str, object] | None) -> None:
        self._row: Mapping[str, object] | None = row

    def first(self) -> Mapping[str, object] | None:
        """The one row, or None."""
        return self._row

    def all(self) -> list[Mapping[str, object]]:
        """Every row."""
        return [self._row] if self._row is not None else []


class _Result:
    def __init__(self, row: Mapping[str, object] | None) -> None:
        self._row: Mapping[str, object] | None = row

    def mappings(self) -> _Rows:
        """The result as mappings."""
        return _Rows(self._row)


class _Session:
    """Answers only the name lookup, with the id of the named character."""

    def __init__(self, ids: Mapping[str, uuid.UUID]) -> None:
        self._ids: Mapping[str, uuid.UUID] = ids

    async def execute(self, statement: object, params: Mapping[str, object] | None = None) -> _Result:
        """Resolve a character name; any other statement is a test error."""
        assert statement is FIND_PLAYER_ID_BY_NAME_SQL, statement
        found = self._ids.get(str((params or {}).get("name")))
        return _Result({"player_id": str(found)} if found is not None else None)

    async def commit(self) -> None:
        """Nothing is written in these tests."""

    async def rollback(self) -> None:
        """Nothing is written in these tests."""


class NamedCharacters:
    """A player registry over named characters in rooms; the name lookup resolves each name to its id."""

    def __init__(self, rooms: Mapping[str, str]) -> None:
        self.ids: dict[str, uuid.UUID] = {name: uuid.uuid4() for name in rooms}
        self._rooms: dict[str, str] = dict(rooms)
        self.registry: PlayerRegistry = PlayerRegistry(self._open, loader=self._load)

    @asynccontextmanager
    async def _open(self) -> AsyncGenerator[DbSession]:
        yield _Session(self.ids)

    async def _load(self, _session: DbSession, player_id: uuid.UUID) -> PlayerAggregate | None:
        for name, known_id in self.ids.items():
            if known_id == player_id:
                return aggregate(raw_row(known_id, name=name, current_room_id=self._rooms[name]))
        return None

    async def move(self, name: str, room_id: str) -> None:
        """Move a character, as a registry unit would."""
        async with self.registry.mutate(self.ids[name]) as player:  # pylint: disable=contextmanager-generator-missing-cleanup  # Reason: @asynccontextmanager always drives this generator to completion; pylint cannot see through the wrapper
            player.row.set_current_room_id(room_id)


@dataclass(frozen=True)
class FakeAdjustmentResult:
    """The only field of `LucidityUpdateResult` that `ground` reads."""

    new_lcd: int


@dataclass
class FakeLucidityService:
    """Lucidity service stand-in: the target is at LCD 0 in ``tier`` (or gone); an adjustment raises ``error`` if
    configured, else grounds to LCD 1."""

    error: Exception | None = None
    tier: str = "catatonic"
    gone: bool = False
    calls: list[tuple[uuid.UUID, str]] = field(default_factory=list)

    async def get_lucidity(self, player_id: uuid.UUID) -> SimpleNamespace:
        """The target's lucidity, or PlayerGoneError."""
        if self.gone:
            raise PlayerGoneError(str(player_id))
        return SimpleNamespace(lcd=0, tier=self.tier)

    async def apply_lucidity_adjustment(  # noqa: PLR0913  # Reason: mirrors LucidityService's signature
        self,
        player_id: uuid.UUID,
        _delta: int,
        *,
        reason_code: str,
        **_extra: object,  # metadata / location_id: accepted to match the real signature, unused here
    ) -> FakeAdjustmentResult:
        """Record the call, then fail or succeed as configured."""
        self.calls.append((player_id, reason_code))
        if self.error is not None:
            raise self.error
        return FakeAdjustmentResult(new_lcd=1)


def ground_request(manager: FakeConnectionManager) -> SimpleNamespace:
    """A request whose app.state carries the services `handle_ground_command` resolves."""
    state = SimpleNamespace(catatonia_registry=None, container=None, connection_manager=manager)
    return SimpleNamespace(app=SimpleNamespace(state=state))
