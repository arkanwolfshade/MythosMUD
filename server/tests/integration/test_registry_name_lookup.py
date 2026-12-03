"""
Integration tests: finding a player by name through the registry (ADR-029 step 9b), against a real database.

``get_player_id_by_name`` is the one place a name becomes an id. It must match the old ``get_player_by_name``: the
active character, without regard to case, and never a soft-deleted one (names are reused after a delete).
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


async def _create_player(
    session_factory: async_sessionmaker[AsyncSession], name: str, *, deleted: bool = False
) -> tuple[UUID, UUID]:
    user_id = uuid.uuid4()
    player_id = uuid.uuid4()
    async with session_factory() as session:
        session.add(
            User(
                id=str(user_id),
                email=f"lookup_{user_id}@example.com",
                username=f"lookup_{str(user_id)[:8]}",
                display_name=f"Lookup {str(user_id)[:8]}",
                hashed_password="hashed",
                is_active=True,
                is_superuser=False,
                is_verified=True,
            )
        )
        await session.flush()
        session.add(Player(player_id=str(player_id), user_id=str(user_id), name=name, is_deleted=deleted))
        await session.commit()
    return player_id, user_id


async def _cleanup(session_factory: async_sessionmaker[AsyncSession], *pairs: tuple[UUID, UUID]) -> None:
    async with session_factory() as session:
        for player_id, user_id in pairs:
            _ = await session.execute(text("DELETE FROM players WHERE player_id = :id"), {"id": str(player_id)})
            _ = await session.execute(text("DELETE FROM users WHERE id = :id"), {"id": str(user_id)})
        await session.commit()


@pytest.mark.asyncio
@pytest.mark.usefixtures("fresh_database_manager")
async def test_a_name_finds_the_active_character_whatever_its_case(
    session_factory: async_sessionmaker[AsyncSession],
) -> None:
    name = f"Seeker{uuid.uuid4().hex[:8]}"
    player = await _create_player(session_factory, name)
    registry = PlayerRegistry(cast(SessionFactory, session_factory), settings=RegistrySettings(idle_ttl_seconds=0))
    try:
        assert await registry.find_id_by_name(name.upper()) == player[0]
        assert await registry.find_id_by_name(name.lower()) == player[0]
        assert await registry.find_id_by_name(f"{name}_nobody") is None

        view = await registry.get_by_name(name.lower())
        assert view is not None and view.row.name == name and view.row.player_id == player[0]
    finally:
        await _cleanup(session_factory, player)


@pytest.mark.asyncio
@pytest.mark.usefixtures("fresh_database_manager")
async def test_a_deleted_character_is_not_found_and_its_name_can_be_reused(
    session_factory: async_sessionmaker[AsyncSession],
) -> None:
    name = f"Reused{uuid.uuid4().hex[:8]}"
    old = await _create_player(session_factory, name, deleted=True)
    registry = PlayerRegistry(cast(SessionFactory, session_factory), settings=RegistrySettings(idle_ttl_seconds=0))
    try:
        assert await registry.find_id_by_name(name) is None

        new = await _create_player(session_factory, name)
        try:
            assert await registry.find_id_by_name(name) == new[0]
        finally:
            await _cleanup(session_factory, new)
    finally:
        await _cleanup(session_factory, old)
