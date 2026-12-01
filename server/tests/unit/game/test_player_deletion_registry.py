"""Deleting a character drops it from the player registry (ADR-029 §3.1, step 8d).

A deleted character that stayed in memory would be read, and written back, until the idle TTL ran out; an online one
is pinned, so it would stay for good.
"""

from __future__ import annotations

import uuid
from types import SimpleNamespace

import pytest

from server.game.player_service import PlayerService
from server.tests.fixtures.shared.player_registry import lucidity_registry


class _Persistence:
    """What the two delete methods read and call; records how many registry commits preceded the delete."""

    def __init__(self, player_id: uuid.UUID) -> None:
        self.user_id: uuid.UUID = uuid.uuid4()
        self.player: SimpleNamespace = SimpleNamespace(
            player_id=str(player_id), user_id=str(self.user_id), name="Seeker", is_deleted=False
        )
        self.deleted: list[str] = []

    async def get_player_by_id(self, player_id: uuid.UUID) -> SimpleNamespace:
        _ = player_id
        return self.player

    async def delete_player(self, player_id: uuid.UUID) -> bool:
        _ = player_id
        self.deleted.append("hard")
        return True

    async def soft_delete_player(self, player_id: uuid.UUID) -> bool:
        _ = player_id
        self.deleted.append("soft")
        return True


class _NoAliases:
    """A hard delete also removes the character's aliases; that store is not under test."""

    async def delete_player_aliases_by_id(self, player_id: str) -> bool:
        _ = player_id
        return True


@pytest.mark.asyncio
@pytest.mark.parametrize("kind", ["hard", "soft"])
async def test_a_deleted_character_is_written_then_dropped_from_the_registry(
    kind: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("server.game.player_service.AliasStorage", _NoAliases)
    player_id = uuid.uuid4()
    harness = lucidity_registry({player_id: None})
    persistence = _Persistence(player_id)
    service = PlayerService(persistence, player_registry=harness.registry)
    async with harness.registry.mutate(player_id) as player:  # pylint: disable=contextmanager-generator-missing-cleanup  # Reason: @asynccontextmanager always drives this generator to completion; pylint cannot see through the wrapper
        player.row.set_stat("current_dp", 1)  # a lazy change, still pending

    if kind == "hard":
        success, _message = await service.delete_player(player_id)
    else:
        success, _message = await service.soft_delete_character(player_id, persistence.user_id)

    assert success is True
    assert persistence.deleted == [kind]
    assert harness.db.commits == 1  # the pending change was written before the delete
    assert not harness.registry.is_loaded(player_id)
