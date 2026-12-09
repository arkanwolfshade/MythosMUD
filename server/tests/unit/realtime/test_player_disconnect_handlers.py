"""
Unit tests for player disconnect handlers.

Tests the player disconnect handling functions.
"""

import uuid
from typing import cast
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from server.api.container_helpers import get_container_service as api_get_container_service

# pylint: disable=protected-access  # Reason: Test file - accessing protected members is standard practice for unit testing
# pylint: disable=redefined-outer-name  # Reason: Test file - pytest fixture parameter names must match fixture names, causing intentional redefinitions
from server.models.player_snapshot import PlayerSnapshot
from server.realtime.player_disconnect_handlers import (
    SESSION_AGE_OFF_SECONDS,
    _cleanup_player_references,
    _collect_disconnect_keys,
    _remove_player_from_online_tracking,
    age_off_disconnected_sessions,
    flush_departing_tutorial_instance,
    handle_player_disconnect_broadcast,
)
from server.services.container_service import get_container_service
from server.services.instance_flush_service import InstanceFlushService


@pytest.fixture
def mock_player():
    """Create mock player."""
    player = MagicMock()
    player.player_id = uuid.uuid4()
    player.name = "TestPlayer"
    return player


@pytest.fixture
def mock_connection_manager():
    """Create mock connection manager."""
    manager = MagicMock()
    manager.async_persistence = MagicMock()
    manager.broadcast_to_room = AsyncMock()
    manager.player_websockets = {}
    manager.player_names = {}
    return manager


@pytest.mark.asyncio
async def test_handle_player_disconnect_broadcast_with_room(mock_connection_manager):
    """Test handle_player_disconnect_broadcast handles disconnect with room."""
    player_id = uuid.uuid4()
    mock_room = MagicMock()
    mock_room.has_player = MagicMock(return_value=True)
    mock_room.player_left = MagicMock()
    mock_connection_manager.async_persistence.get_room_by_id = MagicMock(return_value=mock_room)
    await handle_player_disconnect_broadcast(player_id, "TestPlayer", "room_001", mock_connection_manager)
    mock_room.player_left.assert_called_once()
    mock_connection_manager.broadcast_to_room.assert_awaited_once()


@pytest.mark.asyncio
async def test_handle_player_disconnect_broadcast_no_room(mock_connection_manager):
    """Test handle_player_disconnect_broadcast handles disconnect without room."""
    player_id = uuid.uuid4()
    await handle_player_disconnect_broadcast(player_id, "TestPlayer", None, mock_connection_manager)
    mock_connection_manager.broadcast_to_room.assert_not_awaited()


@pytest.mark.asyncio
async def test_handle_player_disconnect_broadcast_empty_player_name(mock_connection_manager):
    """Test handle_player_disconnect_broadcast handles empty player_name."""
    player_id = uuid.uuid4()
    mock_connection_manager.broadcast_to_room = AsyncMock()
    await handle_player_disconnect_broadcast(player_id, "", "room_001", mock_connection_manager)
    # Should use "Unknown Player" when name is empty
    mock_connection_manager.broadcast_to_room.assert_awaited_once()


def test_collect_disconnect_keys_with_player():
    """Test _collect_disconnect_keys collects keys from player."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    mock_player.player_id = player_id
    uuid_keys, _str_keys = _collect_disconnect_keys(player_id, mock_player)
    assert player_id in uuid_keys


def test_collect_disconnect_keys_no_player():
    """Test _collect_disconnect_keys handles None player."""
    player_id = uuid.uuid4()
    uuid_keys, _str_keys = _collect_disconnect_keys(player_id, None)
    assert player_id in uuid_keys


def test_remove_player_from_online_tracking(mock_connection_manager):
    """Test _remove_player_from_online_tracking removes player."""
    player_id = uuid.uuid4()
    uuid_keys = {player_id}
    str_keys = {"TestPlayer"}
    mock_connection_manager.online_players = {player_id: MagicMock()}
    mock_connection_manager.player_names = {"TestPlayer": player_id}
    mock_connection_manager.room_manager = MagicMock()
    mock_connection_manager.room_manager.remove_player_from_all_rooms = MagicMock()
    _remove_player_from_online_tracking(uuid_keys, str_keys, mock_connection_manager)
    # Function should remove from online_players dictionary
    assert player_id not in mock_connection_manager.online_players


@pytest.mark.asyncio
async def test_handle_player_disconnect_broadcast_room_no_player(mock_connection_manager):
    """Test handle_player_disconnect_broadcast when room exists but player not in room."""
    player_id = uuid.uuid4()
    mock_room = MagicMock()
    mock_room.has_player = MagicMock(return_value=False)  # Player not in room
    mock_connection_manager.async_persistence.get_room_by_id = MagicMock(return_value=mock_room)
    await handle_player_disconnect_broadcast(player_id, "TestPlayer", "room_001", mock_connection_manager)
    mock_room.player_left.assert_not_called()
    mock_connection_manager.broadcast_to_room.assert_awaited_once()


@pytest.mark.asyncio
async def test_handle_player_disconnect_broadcast_no_persistence(mock_connection_manager):
    """Test handle_player_disconnect_broadcast when no async_persistence."""
    player_id = uuid.uuid4()
    mock_connection_manager.async_persistence = None
    await handle_player_disconnect_broadcast(player_id, "TestPlayer", "room_001", mock_connection_manager)
    # Should still broadcast
    mock_connection_manager.broadcast_to_room.assert_awaited_once()


@pytest.mark.asyncio
async def test_handle_player_disconnect_broadcast_no_room_found(mock_connection_manager):
    """Test handle_player_disconnect_broadcast when room not found."""
    player_id = uuid.uuid4()
    mock_connection_manager.async_persistence.get_room_by_id = MagicMock(return_value=None)
    await handle_player_disconnect_broadcast(player_id, "TestPlayer", "room_001", mock_connection_manager)
    # Should still broadcast
    mock_connection_manager.broadcast_to_room.assert_awaited_once()


def test_collect_disconnect_keys_with_user_id():
    """Test _collect_disconnect_keys collects user_id when available."""
    player_id = uuid.uuid4()
    user_id = uuid.uuid4()
    mock_player = MagicMock()
    # Ensure player_id attribute doesn't exist so it falls back to user_id
    del mock_player.player_id
    mock_player.user_id = user_id
    mock_player.name = "TestPlayer"
    uuid_keys, str_keys = _collect_disconnect_keys(player_id, mock_player)
    assert user_id in uuid_keys
    assert "TestPlayer" in str_keys


def test_collect_disconnect_keys_with_string_user_id():
    """Test _collect_disconnect_keys handles string user_id."""
    player_id = uuid.uuid4()
    user_id = "user_001"
    mock_player = MagicMock()
    # Ensure player_id attribute doesn't exist so it falls back to user_id
    del mock_player.player_id
    mock_player.user_id = user_id
    mock_player.name = "TestPlayer"
    _uuid_keys, str_keys = _collect_disconnect_keys(player_id, mock_player)
    assert user_id in str_keys


def test_collect_disconnect_keys_with_player_name():
    """Test _collect_disconnect_keys collects player name."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    mock_player.name = "TestPlayer"
    _uuid_keys, str_keys = _collect_disconnect_keys(player_id, mock_player)
    assert "TestPlayer" in str_keys


def test_collect_disconnect_keys_no_name():
    """Test _collect_disconnect_keys handles player without name."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    # Mock extract_player_name to return None
    with patch("server.realtime.player_disconnect_handlers.extract_player_name", return_value=None):
        uuid_keys, _str_keys = _collect_disconnect_keys(player_id, mock_player)
        assert player_id in uuid_keys


def test_remove_player_from_online_tracking_not_in_online_players(mock_connection_manager):
    """Test _remove_player_from_online_tracking handles player not in online_players."""
    player_id = uuid.uuid4()
    uuid_keys = {player_id}
    str_keys = {"TestPlayer"}
    mock_connection_manager.online_players = {}  # Empty
    mock_connection_manager.room_manager = MagicMock()
    mock_connection_manager.room_manager.remove_player_from_all_rooms = MagicMock()
    _remove_player_from_online_tracking(uuid_keys, str_keys, mock_connection_manager)
    # Should still call remove_player_from_all_rooms
    assert mock_connection_manager.room_manager.remove_player_from_all_rooms.call_count >= 1


def test_cleanup_player_references(mock_connection_manager):
    """Test _cleanup_player_references cleans up all references."""
    player_id = uuid.uuid4()
    mock_connection_manager.online_players = {player_id: MagicMock()}
    mock_connection_manager.last_seen = {player_id: MagicMock()}
    mock_connection_manager.last_active_update_times = {player_id: MagicMock()}
    mock_connection_manager.rate_limiter = MagicMock()
    mock_connection_manager.rate_limiter.remove_player_data = MagicMock()
    mock_connection_manager.message_queue = MagicMock()
    mock_connection_manager.message_queue.remove_player_messages = MagicMock()
    _cleanup_player_references(player_id, mock_connection_manager)
    assert player_id not in mock_connection_manager.online_players
    assert player_id not in mock_connection_manager.last_seen
    assert player_id not in mock_connection_manager.last_active_update_times
    mock_connection_manager.rate_limiter.remove_player_data.assert_called_once()
    mock_connection_manager.message_queue.remove_player_messages.assert_called_once()


def test_cleanup_player_references_partial_cleanup(mock_connection_manager):
    """Test _cleanup_player_references handles missing references gracefully."""
    player_id = uuid.uuid4()
    # Some references don't exist
    mock_connection_manager.online_players = {}
    mock_connection_manager.last_seen = {}
    mock_connection_manager.last_active_update_times = {}
    mock_connection_manager.rate_limiter = MagicMock()
    mock_connection_manager.rate_limiter.remove_player_data = MagicMock()
    mock_connection_manager.message_queue = MagicMock()
    mock_connection_manager.message_queue.remove_player_messages = MagicMock()
    # Should not raise
    _cleanup_player_references(player_id, mock_connection_manager)
    mock_connection_manager.rate_limiter.remove_player_data.assert_called_once()


def test_cleanup_player_references_marks_session_for_aging(mock_connection_manager):
    """Test _cleanup_player_references marks session for 5-min aging instead of immediate removal."""
    player_id = uuid.uuid4()
    session_id = "session_123"
    mock_connection_manager.online_players = {}
    mock_connection_manager.last_seen = {}
    mock_connection_manager.last_active_update_times = {}
    mock_connection_manager.rate_limiter = MagicMock()
    mock_connection_manager.rate_limiter.remove_player_data = MagicMock()
    mock_connection_manager.message_queue = MagicMock()
    mock_connection_manager.message_queue.remove_player_messages = MagicMock()
    mock_connection_manager.player_sessions = {player_id: session_id}
    mock_connection_manager.session_connections = {session_id: []}
    mock_connection_manager.session_disconnect_times = {}

    _cleanup_player_references(player_id, mock_connection_manager)

    # Session kept for aging; disconnect time recorded
    assert session_id in mock_connection_manager.session_disconnect_times
    assert player_id in mock_connection_manager.player_sessions
    assert session_id in mock_connection_manager.session_connections


def test_cleanup_player_references_releases_open_container_sessions(mock_connection_manager: MagicMock):
    """#964: leaving the game releases the shared ContainerService's sessions held by that player."""
    persistence = MagicMock()
    mock_connection_manager.async_persistence = persistence
    player_id, other_player_id = uuid.uuid4(), uuid.uuid4()
    corpse_id, other_corpse_id = uuid.uuid4(), uuid.uuid4()
    service = get_container_service(persistence)
    # The HTTP endpoints go through the api wrapper; it must hand out this same instance.
    assert api_get_container_service(persistence) is service
    _ = service.register_open_session(corpse_id, player_id, "leaver-token")
    _ = service.register_open_session(other_corpse_id, other_player_id, "stayer-token")

    _cleanup_player_references(player_id, mock_connection_manager)

    assert service.get_container_token(corpse_id, player_id) is None
    assert service.get_container_token(other_corpse_id, other_player_id) == "stayer-token"


def test_cleanup_player_references_without_persistence_skips_container_release(mock_connection_manager: MagicMock):
    """No persistence (early startup / tests): nothing to release, and cleanup must not fail."""
    mock_connection_manager.async_persistence = None
    _cleanup_player_references(uuid.uuid4(), mock_connection_manager)


def test_age_off_disconnected_sessions_removes_expired():
    """Test age_off_disconnected_sessions removes sessions older than 5 minutes."""
    manager = MagicMock()
    session_id = "expired_session"
    player_id = uuid.uuid4()
    manager.session_disconnect_times = {session_id: 0}  # Epoch = long ago
    manager.player_sessions = {player_id: session_id}
    manager.session_connections = {session_id: []}

    count = age_off_disconnected_sessions(manager)

    assert count == 1
    assert session_id not in manager.session_disconnect_times
    assert session_id not in manager.session_connections
    assert player_id not in manager.player_sessions


def test_age_off_disconnected_sessions_keeps_recent():
    """Test age_off_disconnected_sessions keeps sessions disconnected less than 5 minutes."""
    import time as time_module

    manager = MagicMock()
    session_id = "recent_session"
    player_id = uuid.uuid4()
    # Disconnect 1 min ago; well under SESSION_AGE_OFF_SECONDS (5 min)
    manager.session_disconnect_times = {session_id: time_module.time() - (SESSION_AGE_OFF_SECONDS - 240)}
    manager.player_sessions = {player_id: session_id}
    manager.session_connections = {session_id: []}

    count = age_off_disconnected_sessions(manager)

    assert count == 0
    assert session_id in manager.session_disconnect_times
    assert session_id in manager.session_connections
    assert player_id in manager.player_sessions


def test_age_off_disconnected_sessions_missing_attrs_returns_zero():
    """Test age_off_disconnected_sessions returns 0 when manager lacks session attrs."""
    manager = MagicMock()
    manager.session_disconnect_times = None
    manager.player_sessions = None
    manager.session_connections = None

    count = age_off_disconnected_sessions(manager)

    assert count == 0


@pytest.mark.asyncio
async def test_handle_player_disconnect_broadcast_room_player_left_called(mock_connection_manager):
    """Test handle_player_disconnect_broadcast calls room.player_left() when player in room."""
    player_id = uuid.uuid4()
    mock_room = MagicMock()
    mock_room.has_player = MagicMock(return_value=True)
    mock_room.player_left = MagicMock()
    mock_connection_manager.async_persistence.get_room_by_id = MagicMock(return_value=mock_room)
    await handle_player_disconnect_broadcast(player_id, "TestPlayer", "room_001", mock_connection_manager)
    # Should call player_left before broadcasting
    mock_room.player_left.assert_called_once_with(str(player_id))


@pytest.mark.asyncio
async def test_handle_player_disconnect_broadcast_no_player_name(mock_connection_manager):
    """Test handle_player_disconnect_broadcast handles None player_name."""
    player_id = uuid.uuid4()
    mock_connection_manager.broadcast_to_room = AsyncMock()
    await handle_player_disconnect_broadcast(player_id, None, "room_001", mock_connection_manager)
    # Should use "Unknown Player" as safe name
    mock_connection_manager.broadcast_to_room.assert_awaited_once()
    call_args = mock_connection_manager.broadcast_to_room.call_args
    assert call_args is not None


def test_collect_disconnect_keys_with_string_canonical_id():
    """Test _collect_disconnect_keys handles string canonical_id."""
    player_id = uuid.uuid4()
    canonical_id_str = "user_001"
    mock_player = MagicMock()
    del mock_player.player_id
    mock_player.user_id = canonical_id_str  # String user_id
    mock_player.name = "TestPlayer"
    uuid_keys, str_keys = _collect_disconnect_keys(player_id, mock_player)
    assert canonical_id_str in str_keys
    assert player_id in uuid_keys


def test_collect_disconnect_keys_with_uuid_canonical_id():
    """Test _collect_disconnect_keys handles UUID canonical_id."""
    player_id = uuid.uuid4()
    canonical_id_uuid = uuid.uuid4()
    mock_player = MagicMock()
    del mock_player.player_id
    mock_player.user_id = canonical_id_uuid  # UUID user_id
    mock_player.name = "TestPlayer"
    uuid_keys, _str_keys = _collect_disconnect_keys(player_id, mock_player)
    assert canonical_id_uuid in uuid_keys
    assert player_id in uuid_keys


def test_collect_disconnect_keys_no_canonical_id():
    """Test _collect_disconnect_keys handles player without canonical_id."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    # No player_id or user_id
    del mock_player.player_id
    if hasattr(mock_player, "user_id"):
        del mock_player.user_id
    mock_player.name = "TestPlayer"
    uuid_keys, str_keys = _collect_disconnect_keys(player_id, mock_player)
    assert player_id in uuid_keys
    # Should still collect name if available
    assert "TestPlayer" in str_keys


class _FlushOwner:
    """Typed stand-in for the ConnectionManager attribute the departure flush reads."""

    def __init__(self, flusher: InstanceFlushService | None) -> None:
        self.instance_flush_service: InstanceFlushService | None = flusher


@pytest.mark.asyncio
async def test_flush_departing_tutorial_instance_flushes_the_players_instance():
    """A real departure flushes the instance but keeps the id, so re-entry builds a fresh one."""
    flush = AsyncMock(return_value=1)
    flusher = MagicMock()
    flusher.configure_mock(flush=flush)
    player = PlayerSnapshot(
        user_id="u", player_id=str(uuid.uuid4()), name="Leaver", tutorial_instance_id="instance_abc"
    )

    await flush_departing_tutorial_instance(player, _FlushOwner(cast(InstanceFlushService, flusher)))

    flush.assert_awaited_once_with("instance_abc")
    assert player.tutorial_instance_id == "instance_abc"


@pytest.mark.asyncio
async def test_flush_departing_tutorial_instance_skips_non_tutorial_players():
    flush = AsyncMock()
    flusher = MagicMock()
    flusher.configure_mock(flush=flush)

    await flush_departing_tutorial_instance(
        PlayerSnapshot(user_id="u", player_id=str(uuid.uuid4()), name="Vet"),
        _FlushOwner(cast(InstanceFlushService, flusher)),
    )
    await flush_departing_tutorial_instance(None, _FlushOwner(cast(InstanceFlushService, flusher)))
    await flush_departing_tutorial_instance(
        PlayerSnapshot(user_id="u", player_id=str(uuid.uuid4()), name="Newbie", tutorial_instance_id="instance_abc"),
        _FlushOwner(None),
    )

    flush.assert_not_awaited()
