"""Every repository read repairs an orphaned room on the copy it returns, and saves nothing (ADR-029 step 8d).

Each read used to write the fallback room itself, behind the player registry's back; a resident aggregate would have
kept the removed room. The registry's loader owns the stored value now.
"""

from __future__ import annotations

import uuid
from collections.abc import AsyncGenerator, Awaitable, Callable
from contextlib import asynccontextmanager
from types import SimpleNamespace
from unittest.mock import patch

import pytest

from server.models.player_snapshot import PlayerSnapshot
from server.models.room import Room
from server.persistence.repositories.player_repository import PlayerRepository

FOYER = "earth_arkhamcity_sanitarium_room_foyer_001"
REMOVED = "earth_arkhamcity_sanitarium_room_removed_001"
PLAYER_ID = uuid.uuid4()


def _row() -> SimpleNamespace:
    """One player row, as the read procedures return it, saved in a room that no longer exists."""
    return SimpleNamespace(
        player_id=PLAYER_ID,
        user_id=uuid.uuid4(),
        name="Seeker",
        inventory="[]",
        current_room_id=REMOVED,
        respawn_room_id=None,
        experience_points=0,
        level=1,
        is_admin=0,
        profession_id=None,
        created_at=None,
        last_active=None,
        stats={},
        is_deleted=False,
        deleted_at=None,
        tutorial_instance_id=None,
        player_flags=0,
        inventory_json="[]",
        equipped_json="{}",
    )


class _ReadSession:
    """Answers every query with the one row, and counts what a read does with the session."""

    def __init__(self) -> None:
        self.executed: int = 0
        self.commits: int = 0

    async def execute(self, statement: object, params: object = None) -> SimpleNamespace:
        _ = (statement, params)
        self.executed += 1
        return SimpleNamespace(fetchall=lambda: [_row()])

    async def commit(self) -> None:
        self.commits += 1


type _Read = Callable[[PlayerRepository], Awaitable[PlayerSnapshot | list[PlayerSnapshot] | None]]

READS: dict[str, _Read] = {
    "by_name": lambda repo: repo.get_player_by_name("Seeker"),
    "by_id": lambda repo: repo.get_player_by_id(PLAYER_ID),
    "by_user": lambda repo: repo.get_players_by_user_id("user"),
    "active_by_user": lambda repo: repo.get_active_players_by_user_id("user"),
    "all": lambda repo: repo.list_players(),
    "in_room": lambda repo: repo.get_players_in_room(REMOVED),
    "batch": lambda repo: repo.get_players_batch([PLAYER_ID]),
}


@pytest.mark.asyncio
@pytest.mark.parametrize("read", list(READS))
async def test_a_read_returns_the_repaired_room_and_writes_nothing(read: str) -> None:
    repository = PlayerRepository(room_cache={FOYER: Room({"id": FOYER})})
    session = _ReadSession()

    @asynccontextmanager
    async def open_session() -> AsyncGenerator[_ReadSession]:
        yield session

    with patch("server.persistence.repositories.player_repository.get_session_maker", return_value=open_session):
        result = await READS[read](repository)

    players = result if isinstance(result, list) else [result]
    assert [player.current_room_id for player in players if player is not None] == [FOYER]
    assert (session.executed, session.commits) == (1, 0)  # the one read; no repair written
