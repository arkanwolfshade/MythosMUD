"""
Integration tests: players read through the registry equal the repository's read, against a real database.

ADR-029 step 9d-1c. The registry reader builds its ``Player`` snapshot from the aggregate; the repository builds the
same ``Player`` from the ``get_player_by_id`` row. Both are exercised on one stored player, including the carried and
equipped items, and the one intended difference is checked: a lazy change is already in the registry's copy while the
row, and so the repository's read, still has the old value.
"""

import json
import uuid
from datetime import UTC, datetime
from typing import cast
from uuid import UUID

import pytest
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from server.game.player_registry import PlayerRegistry, RegistrySettings, SessionFactory
from server.game.player_registry.player_reader import RegistryPlayerReader
from server.models.player import Player, PlayerInventory
from server.models.player_snapshot import PlayerSnapshot
from server.models.user import User
from server.persistence.repositories.player_repository import PlayerRepository

SLING = [{"item_id": "sling", "item_name": "Sling", "slot_type": "backpack", "quantity": 1}]
HAT = {"head": {"item_id": "hat", "item_name": "Hat", "slot_type": "head", "quantity": 1}}


async def _create_player(session_factory: async_sessionmaker[AsyncSession], name: str) -> tuple[UUID, UUID]:
    user_id = uuid.uuid4()
    player_id = uuid.uuid4()
    async with session_factory() as session:
        session.add(
            User(
                id=str(user_id),
                email=f"reader_{user_id}@example.com",
                username=f"reader_{str(user_id)[:8]}",
                display_name=f"Reader {str(user_id)[:8]}",
                hashed_password="hashed",
                is_active=True,
                is_superuser=False,
                is_verified=True,
            )
        )
        await session.flush()
        session.add(
            Player(
                player_id=str(player_id),
                user_id=str(user_id),
                name=name,
                inventory=json.dumps(SLING),
                stats={"current_dp": 12, "max_dp": 20, "position": "standing", "strength": 40},
            )
        )
        await session.flush()
        session.add(
            PlayerInventory(player_id=str(player_id), inventory_json=json.dumps(SLING), equipped_json=json.dumps(HAT))
        )
        await session.commit()
    return player_id, user_id


async def _cleanup(session_factory: async_sessionmaker[AsyncSession], player_id: UUID, user_id: UUID) -> None:
    async with session_factory() as session:
        for table, column, key in (
            ("player_inventories", "player_id", player_id),
            ("players", "player_id", player_id),
            ("users", "id", user_id),
        ):
            _ = await session.execute(text(f"DELETE FROM {table} WHERE {column} = :id"), {"id": str(key)})  # noqa: S608  # nosemgrep: python.sqlalchemy.security.audit.avoid-sqlalchemy-text.avoid-sqlalchemy-text  # Reason: fixed table names, test cleanup
        await session.commit()


def _fields(player: PlayerSnapshot) -> dict[str, object]:
    return {
        "player_id": player.player_id,
        "user_id": player.user_id,
        "name": player.name,
        "current_room_id": player.current_room_id,
        "respawn_room_id": player.respawn_room_id,
        "level": player.level,
        "is_admin": player.is_admin,
        "profession_id": player.profession_id,
        "is_deleted": player.is_deleted,
        "stats": dict(player.get_stats()),
        "inventory": player.get_inventory(),
        "equipped": player.get_equipped_items(),
    }


@pytest.mark.asyncio
@pytest.mark.usefixtures("fresh_database_manager")
async def test_the_registrys_snapshot_equals_the_repositorys_read_of_the_same_stored_player(
    session_factory: async_sessionmaker[AsyncSession],
) -> None:
    name = f"Reader{uuid.uuid4().hex[:8]}"
    player_id, user_id = await _create_player(session_factory, name)
    repository = PlayerRepository(room_cache={})
    reader = RegistryPlayerReader(PlayerRegistry(cast(SessionFactory, session_factory)))
    try:
        stored = await repository.get_player_by_id(player_id)
        by_id = await reader.by_id(player_id, repository.get_player_by_id)
        by_name = await reader.by_name(name.lower(), repository.get_player_by_name)

        assert stored is not None and by_id is not None and by_name is not None
        assert _fields(by_id) == _fields(stored) == _fields(by_name)
        assert by_id.get_equipped_items() == HAT
    finally:
        await _cleanup(session_factory, player_id, user_id)


@pytest.mark.asyncio
@pytest.mark.usefixtures("fresh_database_manager")
async def test_a_lazy_change_is_in_the_registrys_copy_before_the_row_has_it(
    session_factory: async_sessionmaker[AsyncSession],
) -> None:
    name = f"Reader{uuid.uuid4().hex[:8]}"
    player_id, user_id = await _create_player(session_factory, name)
    registry = PlayerRegistry(cast(SessionFactory, session_factory), settings=RegistrySettings(idle_ttl_seconds=60))
    repository = PlayerRepository(room_cache={})
    reader = RegistryPlayerReader(registry)
    try:
        async with registry.mutate(player_id) as player:  # pylint: disable=contextmanager-generator-missing-cleanup  # Reason: @asynccontextmanager always drives this generator to completion; pylint cannot see through the wrapper
            player.row.set_stat("position", "lying")  # lazy: written by the sweep

        fresh = await reader.by_id(player_id, repository.get_player_by_id)
        stale = await repository.get_player_by_id(player_id)

        assert fresh is not None and stale is not None
        assert fresh.get_stats()["position"] == "lying"
        assert stale.get_stats()["position"] == "standing"

        assert await registry.flush_dirty() == 1
        written = await repository.get_player_by_id(player_id)
        assert written is not None and written.get_stats()["position"] == "lying"
    finally:
        await _cleanup(session_factory, player_id, user_id)


@pytest.mark.asyncio
@pytest.mark.usefixtures("fresh_database_manager")
async def test_a_list_read_shows_a_lazy_last_active_before_the_row_has_it(
    session_factory: async_sessionmaker[AsyncSession],
) -> None:
    """``who`` filters on last_active: a player who just connected must not wait for the sweep to appear."""
    name = f"Reader{uuid.uuid4().hex[:8]}"
    player_id, user_id = await _create_player(session_factory, name)
    registry = PlayerRegistry(cast(SessionFactory, session_factory), settings=RegistrySettings(idle_ttl_seconds=60))
    repository = PlayerRepository(room_cache={})
    reader = RegistryPlayerReader(registry)
    seen = datetime(2030, 1, 1, tzinfo=UTC)
    try:
        async with registry.mutate(player_id) as player:  # pylint: disable=contextmanager-generator-missing-cleanup  # Reason: @asynccontextmanager always drives this generator to completion; pylint cannot see through the wrapper
            player.row.touch_last_active(seen)  # lazy: written by the sweep

        rows = await repository.get_players_by_user_id(str(user_id))
        listed = reader.fresh(rows)

        assert len(rows) == len(listed) == 1
        assert rows[0].last_active != seen  # the row still has the old value
        assert listed[0].last_active == seen  # the list read does not
        assert listed[0].name == rows[0].name
    finally:
        await _cleanup(session_factory, player_id, user_id)
