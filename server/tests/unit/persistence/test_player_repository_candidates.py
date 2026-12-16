"""The death tick's prefilter read: players whose DP is not clearly above zero (ADR-029 step 9e-8).

The SQL itself is proved against real Postgres in tests/integration/test_player_death_dp_queries.py; these tests cover
what the module adds around it: mapping the rows onto Players, and wrapping a database failure.
"""

import uuid
from datetime import UTC, datetime
from types import SimpleNamespace, TracebackType
from unittest.mock import patch

import pytest
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.sql.elements import TextClause

from server.exceptions import DatabaseError
from server.persistence.repositories.player_repository import PlayerRepository
from server.persistence.repositories.player_repository_candidates import fetch_players_not_clearly_alive

_GET_SESSION_MAKER = "server.persistence.repositories.player_repository_candidates.get_session_maker"


def _row(name: str, stats: dict[str, object]) -> SimpleNamespace:
    """A result row as get_players_not_clearly_alive() answers it, plus the two NULL inventory columns."""
    return SimpleNamespace(
        player_id=uuid.uuid4(),
        user_id=uuid.uuid4(),
        name=name,
        inventory=None,
        current_room_id="earth_arkhamcity_sanitarium_room_foyer_001",
        respawn_room_id=None,
        experience_points=0,
        level=1,
        is_admin=0,
        profession_id=0,
        created_at=datetime.now(UTC),
        last_active=datetime.now(UTC),
        stats=stats,
        is_deleted=False,
        deleted_at=None,
        tutorial_instance_id=None,
        player_flags=0,
        inventory_json=None,
        equipped_json=None,
    )


class _Result:
    _rows: list[SimpleNamespace]

    def __init__(self, rows: list[SimpleNamespace]) -> None:
        self._rows = rows

    def fetchall(self) -> list[SimpleNamespace]:
        return self._rows


class _Session:
    """What ``async with session_maker() as session`` yields: records the statement, answers rows or raises."""

    rows: list[SimpleNamespace]
    error: Exception | None
    statements: list[TextClause]

    def __init__(self, rows: list[SimpleNamespace], error: Exception | None = None) -> None:
        self.rows = rows
        self.error = error
        self.statements = []

    async def __aenter__(self) -> "_Session":
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, tb: TracebackType | None
    ) -> None:
        return None

    async def execute(self, statement: TextClause) -> _Result:
        self.statements.append(statement)
        if self.error is not None:
            raise self.error
        return _Result(self.rows)


@pytest.mark.asyncio
async def test_rows_become_players_the_predicates_can_judge() -> None:
    session = _Session([_row("Dying", {"current_dp": -5}), _row("Odd", {"current_dp": "abc"})])

    with patch(_GET_SESSION_MAKER, return_value=lambda: session):
        players = await fetch_players_not_clearly_alive()

    assert [player.name for player in players] == ["Dying", "Odd"]
    assert players[0].is_mortally_wounded() and not players[0].is_dead()
    assert players[1].is_mortally_wounded()  # coerce_int("abc") -> 0: the Python predicates keep the final say


@pytest.mark.asyncio
async def test_it_asks_the_prefilter_procedure_for_named_columns() -> None:
    session = _Session([])

    with patch(_GET_SESSION_MAKER, return_value=lambda: session):
        assert await fetch_players_not_clearly_alive() == []

    sql = str(session.statements[0])
    assert "FROM get_players_not_clearly_alive()" in sql
    assert "*" not in sql  # ADR-015: an explicit column list


@pytest.mark.asyncio
async def test_a_database_failure_is_a_database_error() -> None:
    session = _Session([], error=SQLAlchemyError("connection lost"))

    with patch(_GET_SESSION_MAKER, return_value=lambda: session), pytest.raises(DatabaseError):
        _ = await fetch_players_not_clearly_alive()


@pytest.mark.asyncio
async def test_the_repository_exposes_it() -> None:
    session = _Session([_row("Dying", {"current_dp": -5})])

    with patch(_GET_SESSION_MAKER, return_value=lambda: session):
        players = await PlayerRepository(room_cache={}).get_players_not_clearly_alive()

    assert [player.name for player in players] == ["Dying"]
