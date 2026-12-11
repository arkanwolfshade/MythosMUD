"""The persistence layer's by-id, by-name and batch reads come from the player registry once it is wired (step 9d-1c).

Until a reader is wired (a context with no registry) they read through PlayerRepository as they always did, so the
layer works unchanged in tests and tools that construct it alone.
"""

from __future__ import annotations

import uuid
from collections.abc import Awaitable, Callable, Sequence
from typing import cast
from unittest.mock import AsyncMock, patch

import pytest

from server.async_persistence import AsyncPersistenceLayer
from server.game.player_registry.player_reader import RegistryPlayerReader
from server.models.player import Player

PLAYER_ID = uuid.uuid4()


def _player(name: str) -> Player:
    return Player(player_id=str(PLAYER_ID), user_id="user-1", name=name)


class _Reader:
    """Stands in for the registry reader: answers from the registry, and notes the repository read it was given."""

    def __init__(self) -> None:
        self.registry_player: Player = _player("FromTheRegistry")
        self.given: list[object] = []
        self.fresh_of: list[list[str]] = []

    async def by_id(
        self, player_id: uuid.UUID, otherwise: Callable[[uuid.UUID], Awaitable[Player | None]]
    ) -> Player | None:
        _ = player_id
        self.given.append(otherwise)
        return self.registry_player

    async def by_name(self, name: str, otherwise: Callable[[str], Awaitable[Player | None]]) -> Player | None:
        _ = name
        self.given.append(otherwise)
        return self.registry_player

    def fresh(self, players: Sequence[Player]) -> list[Player]:
        self.fresh_of.append([player.name for player in players])
        return [self.registry_player for _ in players]

    async def many(
        self, player_ids: Sequence[uuid.UUID], otherwise: Callable[[list[uuid.UUID]], Awaitable[list[Player]]]
    ) -> dict[uuid.UUID, Player]:
        _ = player_ids
        self.given.append(otherwise)
        return {PLAYER_ID: self.registry_player}


class _Repository:
    """The repository reads the layer falls back to, recording that they ran."""

    def __init__(self) -> None:
        self.database_player: Player = _player("FromTheDatabase")
        self.read: list[str] = []

    async def get_player_by_id(self, player_id: uuid.UUID) -> Player | None:
        _ = player_id
        self.read.append("by_id")
        return self.database_player

    async def get_player_by_name(self, name: str) -> Player | None:
        _ = name
        self.read.append("by_name")
        return self.database_player

    async def get_players_batch(self, player_ids: list[uuid.UUID]) -> list[Player]:
        _ = player_ids
        self.read.append("batch")
        return [self.database_player]

    async def get_players_by_user_id(self, user_id: str) -> list[Player]:
        _ = user_id
        return [self.database_player]

    async def get_active_players_by_user_id(self, user_id: str) -> list[Player]:
        _ = user_id
        return [self.database_player]

    async def get_player_by_user_id(self, user_id: str) -> Player | None:
        _ = user_id
        return self.database_player if user_id == "user-1" else None

    async def list_players(self) -> list[Player]:
        return [self.database_player]

    async def get_players_not_clearly_alive(self) -> list[Player]:
        return [self.database_player]

    async def get_players_in_room(self, room_id: str) -> list[Player]:
        _ = room_id
        return [self.database_player]


def _layer(reader: _Reader | None) -> tuple[AsyncPersistenceLayer, _Repository]:
    layer = AsyncPersistenceLayer(_skip_room_cache=True)
    repository = _Repository()
    layer.set_player_reader(cast(RegistryPlayerReader, cast(object, reader)) if reader is not None else None)
    return layer, repository


@pytest.mark.asyncio
async def test_with_a_reader_wired_players_come_from_the_registry() -> None:
    reader = _Reader()
    layer, repository = _layer(reader)

    with patch.object(layer, "_player_repo", repository):
        by_id = await layer.get_player_by_id(PLAYER_ID)
        by_name = await layer.get_player_by_name("Seeker")
        batch = await layer.get_players_batch([PLAYER_ID])

    assert by_id is reader.registry_player and by_name is reader.registry_player
    assert batch == {PLAYER_ID: reader.registry_player}
    assert repository.read == []
    # The reader is handed the repository's own read to use only when the registry cannot answer.
    assert reader.given == [repository.get_player_by_id, repository.get_player_by_name, repository.get_players_batch]


@pytest.mark.asyncio
async def test_with_no_reader_wired_the_repository_answers() -> None:
    layer, repository = _layer(None)

    with (
        patch.object(layer, "_player_repo", repository),
        patch.object(layer, "_ensure_room_cache_loaded", new_callable=AsyncMock),
    ):
        by_id = await layer.get_player_by_id(PLAYER_ID)
        by_name = await layer.get_player_by_name("Seeker")
        batch = await layer.get_players_batch([PLAYER_ID])

    assert by_id is repository.database_player and by_name is repository.database_player
    assert batch == {PLAYER_ID: repository.database_player}
    assert repository.read == ["by_id", "by_name", "batch"]


@pytest.mark.asyncio
async def test_an_empty_batch_asks_nobody() -> None:
    reader = _Reader()
    layer, repository = _layer(reader)

    with patch.object(layer, "_player_repo", repository):
        assert await layer.get_players_batch([]) == {}

    assert reader.given == [] and repository.read == []


@pytest.mark.asyncio
async def test_list_reads_show_the_registrys_copy_of_players_it_holds() -> None:
    """A held player's lazy columns (``last_active``) are newer than the row, so list reads swap the copy in."""
    reader = _Reader()
    layer, repository = _layer(reader)

    with (
        patch.object(layer, "_player_repo", repository),
        patch.object(layer, "_ensure_room_cache_loaded", new_callable=AsyncMock),
    ):
        everyone = await layer.list_players()
        by_user = await layer.get_players_by_user_id("user-1")
        active = await layer.get_active_players_by_user_id("user-1")
        first = await layer.get_player_by_user_id("user-1")
        nobody = await layer.get_player_by_user_id("no-such-user")
        dp_candidates = await layer.get_players_not_clearly_alive()

    assert everyone == by_user == active == dp_candidates == [reader.registry_player]
    assert first is reader.registry_player and nobody is None
    assert reader.fresh_of == [["FromTheDatabase"]] * 5  # the lookup that found nobody swaps nothing


@pytest.mark.asyncio
async def test_list_reads_are_the_rows_when_no_reader_is_wired() -> None:
    layer, repository = _layer(None)

    with (
        patch.object(layer, "_player_repo", repository),
        patch.object(layer, "_ensure_room_cache_loaded", new_callable=AsyncMock),
    ):
        assert await layer.list_players() == [repository.database_player]
        assert await layer.get_players_not_clearly_alive() == [repository.database_player]
        assert await layer.get_player_by_user_id("user-1") is repository.database_player


@pytest.mark.asyncio
async def test_players_in_a_room_stay_the_rows_because_the_room_is_what_selects_them() -> None:
    reader = _Reader()
    layer, repository = _layer(reader)

    with (
        patch.object(layer, "_player_repo", repository),
        patch.object(layer, "_ensure_room_cache_loaded", new_callable=AsyncMock),
    ):
        assert await layer.get_players_in_room("room-1") == [repository.database_player]

    assert reader.fresh_of == []
