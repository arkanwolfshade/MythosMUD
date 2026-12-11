"""Unit tests for PlayerRespawnWrapper."""

# pyright: reportAny=false
# Reason: unittest.mock.MagicMock/AsyncMock inherit Any in typeshed (NonCallableMock(Base, Any)); these tests
# drive the code through mocked sessions, services and connection managers, so mock attribute access is Any.

import datetime
import uuid
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock

import pytest

from server.exceptions import ValidationError
from server.game.player_respawn_wrapper import PlayerRespawnWrapper
from server.services.player_respawn_service import LIMBO_ROOM_ID


def _dead_player(name: str = "Corpse") -> MagicMock:
    p = MagicMock()
    p.name = name
    p.player_id = uuid.uuid4()
    p.user_id = "user-1"
    p.current_room_id = LIMBO_ROOM_ID
    p.last_active = datetime.datetime.now(datetime.UTC)
    p.is_dead.return_value = True
    p.get_stats.return_value = {"current_dp": -10, "max_dp": 100}
    return p


def _wrapper_for(*players: MagicMock) -> PlayerRespawnWrapper:
    """A wrapper whose persistence reports ``players`` as the user's active characters."""
    return PlayerRespawnWrapper(MagicMock(get_active_players_by_user_id=AsyncMock(return_value=list(players))))


@pytest.mark.asyncio
async def test_respawn_player_by_user_id_no_players() -> None:
    wrapper = _wrapper_for()
    with pytest.raises(ValidationError):
        _ = await wrapper.respawn_player_by_user_id("user-1", MagicMock(), MagicMock(), MagicMock())


@pytest.mark.asyncio
async def test_respawn_player_by_user_id_not_dead() -> None:
    alive = MagicMock(is_dead=MagicMock(return_value=False), current_room_id="room-a")
    alive.get_stats.return_value = {"current_dp": 50}
    wrapper = _wrapper_for(alive)
    with pytest.raises(ValidationError):
        _ = await wrapper.respawn_player_by_user_id("user-1", MagicMock(), MagicMock(), MagicMock())


@pytest.mark.asyncio
async def test_respawn_player_by_user_id_success() -> None:
    player = _dead_player()
    wrapper = _wrapper_for(player)
    respawn_service = MagicMock()
    respawn_service.player_view = AsyncMock(return_value=None)
    respawn_service.respawn_player = AsyncMock(return_value=True)
    room = MagicMock()
    room.to_dict.return_value = {"id": "room-spawn", "name": "Arkham"}
    persistence = MagicMock()
    persistence.get_room_by_id.return_value = room
    result = await wrapper.respawn_player_by_user_id("user-1", MagicMock(), respawn_service, persistence)
    assert result["success"] is True
    assert result["player"]["name"] == "Corpse"


@pytest.mark.asyncio
async def test_respawn_player_by_user_id_reports_what_the_registry_holds() -> None:
    """The respawn writes the player registry, not the loaded row (ADR-029 step 6a): the response reads it."""
    player = _dead_player()
    wrapper = _wrapper_for(player)
    respawn_service = MagicMock()
    respawn_service.respawn_player = AsyncMock(return_value=True)
    respawned = SimpleNamespace(
        row=SimpleNamespace(current_room_id="room-spawn", stats={"current_dp": 30, "max_dp": 30})
    )
    respawn_service.player_view = AsyncMock(return_value=respawned)
    persistence = MagicMock()
    persistence.get_room_by_id.return_value = None

    result = await wrapper.respawn_player_by_user_id("user-1", MagicMock(), respawn_service, persistence)

    assert result["player"]["current_room_id"] == "room-spawn"
    assert (result["player"]["dp"], result["player"]["max_dp"]) == (30, 30)
    respawn_service.respawn_player.assert_awaited_once_with(uuid.UUID(str(player.player_id)))


@pytest.mark.asyncio
async def test_respawn_player_by_user_id_multiple_dead_picks_most_recent() -> None:
    older = _dead_player("Older")
    older.last_active = datetime.datetime(2020, 1, 1, tzinfo=datetime.UTC)
    newer = _dead_player("Newer")
    newer.last_active = datetime.datetime(2025, 1, 1, tzinfo=datetime.UTC)
    wrapper = _wrapper_for(older, newer)
    respawn_service = MagicMock()
    respawn_service.player_view = AsyncMock(return_value=None)
    respawn_service.respawn_player = AsyncMock(return_value=True)
    persistence = MagicMock()
    # Reason: TEST_MOCK - persistence is a MagicMock; attribute access is inherently Any.
    # Appropriate because: same unsuppressed mock convention as the other tests in this file.
    persistence.get_room_by_id.return_value = None
    result = await wrapper.respawn_player_by_user_id("user-1", MagicMock(), respawn_service, persistence)
    assert result["player"]["name"] == "Newer"


def _respawn_service(*characters: tuple[MagicMock, int | None]) -> MagicMock:
    """A respawn service whose registry-backed ``current_lcd`` answers each character's LCD (None: no such player)."""
    lcd_by_player = {str(p.player_id): lcd for p, lcd in characters}

    async def current_lcd(player_id: uuid.UUID) -> int | None:
        return lcd_by_player.get(str(player_id))

    service = MagicMock()
    service.current_lcd = AsyncMock(side_effect=current_lcd)
    service.respawn_player_from_delirium = AsyncMock(return_value=True)
    service.player_view = AsyncMock(return_value=None)
    return service


@pytest.mark.asyncio
async def test_respawn_from_delirium_player_not_found() -> None:
    wrapper = _wrapper_for()
    with pytest.raises(ValidationError):
        _ = await wrapper.respawn_player_from_delirium_by_user_id(
            "user-1", MagicMock(), _respawn_service(), MagicMock()
        )


@pytest.mark.asyncio
async def test_respawn_from_delirium_not_delirious() -> None:
    characters = ((_dead_player("Fine"), 50), (_dead_player("NoRecord"), None))
    wrapper = _wrapper_for(*(player for player, _ in characters))
    with pytest.raises(ValidationError):
        _ = await wrapper.respawn_player_from_delirium_by_user_id(
            "user-1", MagicMock(), _respawn_service(*characters), MagicMock()
        )


@pytest.mark.asyncio
async def test_respawn_from_delirium_picks_the_delirious_character_among_several() -> None:
    """Regression: an account with two characters made the lookup raise "Multiple rows were found"."""
    fine, delirious = _dead_player("Fine"), _dead_player("Delirious")
    wrapper = _wrapper_for(fine, delirious)
    respawn_service = _respawn_service((fine, 70), (delirious, -10))
    persistence = MagicMock()
    persistence.get_room_by_id.return_value = None

    result = await wrapper.respawn_player_from_delirium_by_user_id("user-1", MagicMock(), respawn_service, persistence)

    respawn_service.respawn_player_from_delirium.assert_awaited_once_with(delirious.player_id)
    assert result["player"]["name"] == "Delirious"


@pytest.mark.asyncio
async def test_respawn_from_delirium_prefers_the_most_recently_active_delirious_character() -> None:
    older, newer = _dead_player("Older"), _dead_player("Newer")
    older.last_active = datetime.datetime(2026, 1, 1, tzinfo=datetime.UTC)
    newer.last_active = datetime.datetime(2026, 6, 1, tzinfo=datetime.UTC)
    wrapper = _wrapper_for(older, newer)
    respawn_service = _respawn_service((older, -12), (newer, -10))
    persistence = MagicMock()
    persistence.get_room_by_id.return_value = None

    result = await wrapper.respawn_player_from_delirium_by_user_id("user-1", MagicMock(), respawn_service, persistence)

    assert result["player"]["name"] == "Newer"


@pytest.mark.asyncio
async def test_respawn_from_delirium_success() -> None:
    player = _dead_player("Delirious")
    wrapper = _wrapper_for(player)
    respawn_service = _respawn_service((player, -15))
    persistence = MagicMock()
    persistence.get_room_by_id.return_value = None
    result = await wrapper.respawn_player_from_delirium_by_user_id("user-1", MagicMock(), respawn_service, persistence)
    assert result["success"] is True
    assert "lucidity" in result["player"]
