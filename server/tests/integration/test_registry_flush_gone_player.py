"""
Integration test: a lazy flush for a player whose row was deleted behind the registry drops the entry.

A default or changed ``player_lucidity`` row cannot be written once its ``players`` row is gone: the foreign key
fails every time. The registry used to retry that write once a minute for as long as the server ran, holding the
entry (dirty entries are never evicted) and raising an error alert. It now confirms the row is gone and drops the
entry instead. Seen in the e2e integration stage, where a test deleted its player with SQL while the live
passive-flux tick had just changed the player's lucidity.
"""

import uuid
from typing import cast
from uuid import UUID

import pytest
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from server.game.player_registry import PlayerRegistry, RegistrySettings, SessionFactory
from server.models.player import Player
from server.models.user import User


async def _create_player(session_factory: async_sessionmaker[AsyncSession]) -> tuple[UUID, UUID]:
    user_id, player_id = uuid.uuid4(), uuid.uuid4()
    async with session_factory() as session:
        session.add(
            User(
                id=str(user_id),
                email=f"gone_{user_id}@example.com",
                username=f"gone_{str(user_id)[:8]}",
                display_name=f"Gone {str(user_id)[:8]}",
                hashed_password="hashed",
                is_active=True,
                is_superuser=False,
                is_verified=True,
            )
        )
        await session.flush()
        session.add(Player(player_id=str(player_id), user_id=str(user_id), name=f"Gone{uuid.uuid4().hex[:8]}"))
        await session.commit()
    return player_id, user_id


async def _delete(session_factory: async_sessionmaker[AsyncSession], table: str, column: str, key: UUID) -> None:
    async with session_factory() as session:
        _ = await session.execute(text(f"DELETE FROM {table} WHERE {column} = :id"), {"id": str(key)})  # noqa: S608  # nosemgrep: python.sqlalchemy.security.audit.avoid-sqlalchemy-text.avoid-sqlalchemy-text  # Reason: fixed table names, test setup and cleanup
        await session.commit()


@pytest.mark.asyncio
@pytest.mark.usefixtures("fresh_database_manager")
async def test_a_lazy_flush_for_a_deleted_player_drops_the_entry(
    session_factory: async_sessionmaker[AsyncSession],
) -> None:
    player_id, user_id = await _create_player(session_factory)
    registry = PlayerRegistry(cast(SessionFactory, session_factory), settings=RegistrySettings(idle_ttl_seconds=60))
    try:
        async with registry.mutate(player_id) as player:  # pylint: disable=contextmanager-generator-missing-cleanup  # Reason: @asynccontextmanager always drives this generator to completion; pylint cannot see through the wrapper
            _ = player.lucidity.set(lcd=90)  # lazy: the sweep writes the player_lucidity row
        await _delete(session_factory, "players", "player_id", player_id)  # deleted behind the registry's back

        assert await registry.flush_dirty() == 0  # the foreign key fails; the row is confirmed gone

        assert not registry.is_loaded(player_id)
        assert await registry.flush_dirty() == 0  # nothing left to retry
    finally:
        await _delete(session_factory, "players", "player_id", player_id)
        await _delete(session_factory, "users", "id", user_id)
