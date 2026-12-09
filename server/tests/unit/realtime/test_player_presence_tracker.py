"""
Unit tests for player presence tracker.

Tests the player_presence_tracker module functions.
"""

import json
import uuid
from collections.abc import Iterable
from typing import cast
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from server.constants.instance_rooms import PENDING_INSTANCE_ID
from server.exceptions import DatabaseError
from server.game.instance_manager import InstanceManager
from server.game.items.constants import INSTANCE_BOUND_FLAG
from server.game.player_creation_service import TUTORIAL_TEMPLATE_ID
from server.game.player_registry import DbSession, PlayerAggregate, PlayerRegistry
from server.models.corruption import CorruptionTier
from server.models.player_snapshot import PlayerSnapshot
from server.models.room import Room
from server.realtime.player_presence_tracker import (
    _acquire_disconnect_lock,
    _build_player_info,
    _resolve_room_id,
    _resolve_room_id_for_tutorial_reconnect,  # pyright: ignore[reportPrivateUsage] -- unit-tested directly, same as the other private helpers imported here
    _should_skip_disconnect,
    _warm_corruption_tier_cache,  # pyright: ignore[reportPrivateUsage] -- unit-tested directly, same as the other private helpers imported here
    broadcast_connection_message_impl,
    track_player_connected_impl,
    track_player_disconnected_impl,
)
from server.services.corruption_tier_cache import corruption_tier_cache
from server.tests.fixtures.shared.player_registry import FakeDatabase, aggregate, raw_row
from server.tests.unit.game.player_registry.fakes import FakeLoader


@pytest.fixture(autouse=True)
def _clear_corruption_tier_cache():  # pytest autouse fixture, used implicitly
    """The tier cache is a module-level singleton (#815) -- reset it around each test."""
    yield
    corruption_tier_cache._tiers.clear()  # noqa: SLF001  # pyright: ignore[reportPrivateUsage]


def test_warm_corruption_tier_cache_reads_the_players_stat():
    """#815: connect-time warming must reflect the player's real stored value, not the cache
    miss-default -- this is what closes the relog-staleness gap the cache otherwise has."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    mock_player.get_stats = MagicMock(return_value={"corruption": 80})

    _warm_corruption_tier_cache(player_id, mock_player)

    assert corruption_tier_cache.get_tier(player_id) is CorruptionTier.WARPED


def test_warm_corruption_tier_cache_defaults_to_pure_when_stat_missing():
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    mock_player.get_stats = MagicMock(return_value={})

    _warm_corruption_tier_cache(player_id, mock_player)

    assert corruption_tier_cache.get_tier(player_id) is CorruptionTier.PURE


@pytest.mark.asyncio
async def test_track_player_connected_impl_warms_corruption_tier_cache():
    """#815: a freshly-connected player's real tier must be readable immediately, without waiting
    for their next corruption adjustment (the cache's only other writer)."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    mock_player.current_room_id = "room_123"
    mock_player.tutorial_instance_id = None
    mock_player.get_stats = MagicMock(return_value={"corruption": 60})
    mock_manager = MagicMock()
    mock_manager.online_players = {}
    mock_manager.player_websockets = {player_id: ["conn_1"]}
    mock_manager.grace_period_players = {}
    mock_manager.mark_player_seen = MagicMock()
    # handle_new_connection_setup is mocked below, so the room-resolution path it would otherwise
    # feed through async_persistence never actually runs -- no need to configure it here.

    with (
        patch("server.realtime.player_presence_tracker.handle_new_connection_setup", new_callable=AsyncMock),
        patch("server.realtime.player_presence_tracker.get_player_position", return_value="standing"),
        patch("server.realtime.player_presence_tracker.extract_player_name", return_value="TestPlayer"),
    ):
        await track_player_connected_impl(player_id, mock_player, "websocket", mock_manager)

    assert corruption_tier_cache.get_tier(player_id) is CorruptionTier.CORRUPTED


def test_build_player_info_new_connection():
    """Test _build_player_info() creates new player info."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    mock_player.level = 5
    mock_player.current_room_id = "room_123"
    mock_manager = MagicMock()
    mock_manager.player_websockets = {player_id: ["conn_1", "conn_2"]}

    with patch(
        "server.realtime.player_presence_tracker.get_player_position",
        return_value="standing",
    ):
        with patch(
            "server.realtime.player_presence_tracker.extract_player_name",
            return_value="TestPlayer",
        ):
            player_info = _build_player_info(player_id, mock_player, "websocket", mock_manager, True)

            assert player_info["player_id"] == player_id
            assert player_info["player_name"] == "TestPlayer"
            assert player_info["level"] == 5
            assert player_info["current_room_id"] == "room_123"
            assert player_info["position"] == "standing"
            assert "websocket" in player_info["connection_types"]
            assert player_info["total_connections"] == 2
            assert "connected_at" in player_info


def test_build_player_info_existing_connection():
    """Test _build_player_info() updates existing player info."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    mock_player.level = 5
    mock_manager = MagicMock()
    mock_manager.player_websockets = {player_id: ["conn_1"]}
    existing_info = {
        "connected_at": 1234567890.0,
        "connection_types": {"websocket"},
        "position": "sitting",
    }
    mock_manager.online_players = {player_id: existing_info}

    with patch(
        "server.realtime.player_presence_tracker.get_player_position",
        return_value="standing",
    ):
        with patch(
            "server.realtime.player_presence_tracker.extract_player_name",
            return_value="TestPlayer",
        ):
            player_info = _build_player_info(player_id, mock_player, "websocket", mock_manager, False)

            assert player_info["connected_at"] == 1234567890.0
            assert "websocket" in player_info["connection_types"]
            assert player_info["position"] == "sitting"  # Preserved from existing


def test_build_player_info_no_level():
    """Test _build_player_info() handles player without level."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    del mock_player.level  # Remove level attribute
    mock_manager = MagicMock()
    mock_manager.player_websockets = {}

    with patch(
        "server.realtime.player_presence_tracker.get_player_position",
        return_value="standing",
    ):
        with patch(
            "server.realtime.player_presence_tracker.extract_player_name",
            return_value="TestPlayer",
        ):
            player_info = _build_player_info(player_id, mock_player, "websocket", mock_manager, True)

            assert player_info["level"] == 1  # Default value


def test_resolve_room_id_no_persistence():
    """Test _resolve_room_id() returns room_id when no persistence."""
    mock_player = MagicMock()
    mock_player.current_room_id = "room_123"
    mock_manager = MagicMock()
    mock_manager.async_persistence = None

    result = _resolve_room_id(mock_player, mock_manager)

    assert result == "room_123"


def test_resolve_room_id_no_room_id():
    """Test _resolve_room_id() returns None when no room_id."""
    mock_player = MagicMock()
    del mock_player.current_room_id
    mock_manager = MagicMock()
    mock_manager.async_persistence = MagicMock()

    result = _resolve_room_id(mock_player, mock_manager)

    assert result is None


def test_resolve_room_id_success():
    """Test _resolve_room_id() resolves canonical room ID."""
    mock_player = MagicMock()
    mock_player.current_room_id = "room_123"
    mock_manager = MagicMock()
    mock_room = MagicMock()
    mock_room.id = "canonical_room_123"
    mock_manager.async_persistence = MagicMock()
    mock_manager.async_persistence.get_room_by_id = MagicMock(return_value=mock_room)

    result = _resolve_room_id(mock_player, mock_manager)

    assert result == "canonical_room_123"


def test_resolve_room_id_room_no_id():
    """Test _resolve_room_id() returns original when room has no id."""
    mock_player = MagicMock()
    mock_player.current_room_id = "room_123"
    mock_manager = MagicMock()
    mock_room = MagicMock()
    del mock_room.id  # Room has no id attribute
    mock_manager.async_persistence = MagicMock()
    mock_manager.async_persistence.get_room_by_id = MagicMock(return_value=mock_room)

    result = _resolve_room_id(mock_player, mock_manager)

    assert result == "room_123"


@pytest.mark.asyncio
async def test_track_player_connected_impl_new_connection():
    """Test track_player_connected_impl() tracks new connection."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    mock_player.current_room_id = "room_123"
    mock_player.tutorial_instance_id = None  # Skip tutorial reconnect path
    mock_manager = MagicMock()
    mock_manager.online_players = {}
    mock_manager.player_websockets = {player_id: ["conn_1"]}
    mock_manager.grace_period_players = {}
    mock_manager.mark_player_seen = MagicMock()
    mock_manager.async_persistence = MagicMock()
    mock_room = MagicMock()
    mock_room.id = "room_123"
    mock_manager.async_persistence.get_room_by_id = MagicMock(return_value=mock_room)

    with patch(
        "server.realtime.player_presence_tracker.handle_new_connection_setup",
        new_callable=AsyncMock,
    ) as mock_setup:
        with patch(
            "server.realtime.player_presence_tracker.get_player_position",
            return_value="standing",
        ):
            with patch(
                "server.realtime.player_presence_tracker.extract_player_name",
                return_value="TestPlayer",
            ):
                with patch("server.realtime.player_presence_tracker.logger") as mock_logger:
                    await track_player_connected_impl(player_id, mock_player, "websocket", mock_manager)

                    assert player_id in mock_manager.online_players
                    mock_manager.mark_player_seen.assert_called_once_with(player_id)
                    mock_setup.assert_called_once()
                    mock_logger.info.assert_called_once()


@pytest.mark.asyncio
async def test_track_player_connected_impl_existing_connection():
    """Test track_player_connected_impl() tracks additional connection."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    mock_manager = MagicMock()
    mock_manager.online_players = {player_id: {"connected_at": 1234567890.0}}
    mock_manager.player_websockets = {player_id: ["conn_1"]}
    mock_manager.grace_period_players = {}
    mock_manager.mark_player_seen = MagicMock()

    with patch(
        "server.realtime.player_presence_tracker.get_player_position",
        return_value="standing",
    ):
        with patch(
            "server.realtime.player_presence_tracker.extract_player_name",
            return_value="TestPlayer",
        ):
            with patch("server.realtime.player_presence_tracker.logger") as mock_logger:
                await track_player_connected_impl(player_id, mock_player, "websocket", mock_manager)

                mock_manager.mark_player_seen.assert_called_once_with(player_id)
                mock_logger.info.assert_called_once()
                # Should log "Player additional connection tracked"


@pytest.mark.asyncio
async def test_track_player_connected_impl_reconnect_during_grace():
    """Reconnect during disconnect grace must run enter setup (player_entered_game)."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    mock_player.current_room_id = "room_123"
    mock_player.tutorial_instance_id = None
    mock_manager = MagicMock()
    mock_manager.online_players = {player_id: {"connected_at": 1234567890.0}}
    mock_manager.player_websockets = {player_id: ["conn_1"]}
    mock_manager.grace_period_players = {player_id: MagicMock()}
    mock_manager.mark_player_seen = MagicMock()
    mock_manager.async_persistence = MagicMock()
    mock_room = MagicMock()
    mock_room.id = "room_123"
    mock_manager.async_persistence.get_room_by_id = MagicMock(return_value=mock_room)

    with patch(
        "server.realtime.player_presence_tracker.handle_new_connection_setup",
        new_callable=AsyncMock,
    ) as mock_setup:
        with patch(
            "server.realtime.player_presence_tracker.get_player_position",
            return_value="standing",
        ):
            with patch(
                "server.realtime.player_presence_tracker.extract_player_name",
                return_value="TestPlayer",
            ):
                await track_player_connected_impl(player_id, mock_player, "websocket", mock_manager)

                mock_setup.assert_called_once()
                mock_manager.mark_player_seen.assert_called_once_with(player_id)


@pytest.mark.asyncio
async def test_track_player_connected_impl_reconnect_sends_catchup():
    """#297: reconnect during disconnect grace with a DP drop sends a catch-up message,
    and does so before the caller's subsequent cancel_grace_period would tear the snapshot down.
    """
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    mock_player.current_room_id = "room_123"
    mock_player.tutorial_instance_id = None
    mock_player.configure_mock(
        **{"get_stats.return_value": {"current_dp": 12, "max_dp": 20}, "is_dead.return_value": False}
    )
    mock_manager = MagicMock()
    mock_manager.online_players = {player_id: {"connected_at": 1234567890.0}}
    mock_manager.player_websockets = {player_id: ["conn_1"]}
    mock_manager.grace_period_players = {player_id: MagicMock()}
    mock_manager.grace_period_snapshots = {player_id: {"current_dp": 20, "max_dp": 20}}
    mock_manager.mark_player_seen = MagicMock()
    send_personal_message = AsyncMock()
    mock_manager.send_personal_message = send_personal_message
    mock_room = MagicMock()
    mock_room.id = "room_123"
    mock_manager.configure_mock(**{"async_persistence.get_room_by_id.return_value": mock_room})

    with patch(
        "server.realtime.player_presence_tracker.handle_new_connection_setup",
        new_callable=AsyncMock,
    ):
        with patch(
            "server.realtime.player_presence_tracker.get_player_position",
            return_value="standing",
        ):
            with patch(
                "server.realtime.player_presence_tracker.extract_player_name",
                return_value="TestPlayer",
            ):
                await track_player_connected_impl(player_id, mock_player, "websocket", mock_manager)

    send_personal_message.assert_called_once()
    sent_player_id, sent_event = cast(
        "tuple[uuid.UUID, dict[str, dict[str, str]]]", send_personal_message.call_args.args
    )
    assert sent_player_id == player_id
    assert "8 damage" in sent_event["data"]["result"]


@pytest.mark.asyncio
async def test_track_player_connected_impl_new_connection_no_catchup():
    """A brand-new connection (not a grace reconnect) must never send a catch-up message."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    mock_player.current_room_id = "room_123"
    mock_player.tutorial_instance_id = None
    mock_player.configure_mock(**{"get_stats.return_value": {"current_dp": 12, "max_dp": 20}})
    mock_manager = MagicMock()
    mock_manager.online_players = {}
    mock_manager.player_websockets = {}
    mock_manager.grace_period_players = {}
    mock_manager.grace_period_snapshots = {}
    mock_manager.mark_player_seen = MagicMock()
    send_personal_message = AsyncMock()
    mock_manager.send_personal_message = send_personal_message
    mock_room = MagicMock()
    mock_room.id = "room_123"
    mock_manager.configure_mock(**{"async_persistence.get_room_by_id.return_value": mock_room})

    with patch(
        "server.realtime.player_presence_tracker.handle_new_connection_setup",
        new_callable=AsyncMock,
    ):
        with patch(
            "server.realtime.player_presence_tracker.get_player_position",
            return_value="standing",
        ):
            with patch(
                "server.realtime.player_presence_tracker.extract_player_name",
                return_value="TestPlayer",
            ):
                await track_player_connected_impl(player_id, mock_player, "websocket", mock_manager)

    send_personal_message.assert_not_called()


@pytest.mark.asyncio
async def test_track_player_connected_impl_no_room_id():
    """Test track_player_connected_impl() handles player with no room_id."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    del mock_player.current_room_id
    mock_player.tutorial_instance_id = None  # Skip tutorial reconnect path
    mock_manager = MagicMock()
    mock_manager.online_players = {}
    mock_manager.player_websockets = {player_id: ["conn_1"]}
    mock_manager.grace_period_players = {}
    mock_manager.mark_player_seen = MagicMock()

    with patch(
        "server.realtime.player_presence_tracker.handle_new_connection_setup",
        new_callable=AsyncMock,
    ) as mock_setup:
        with patch(
            "server.realtime.player_presence_tracker.get_player_position",
            return_value="standing",
        ):
            with patch(
                "server.realtime.player_presence_tracker.extract_player_name",
                return_value="TestPlayer",
            ):
                await track_player_connected_impl(player_id, mock_player, "websocket", mock_manager)

                # Should not call setup when no room_id
                mock_setup.assert_not_called()


@pytest.mark.asyncio
async def test_track_player_connected_impl_error():
    """Test track_player_connected_impl() handles errors."""

    player_id = uuid.uuid4()
    mock_player = MagicMock()
    mock_manager = MagicMock()
    mock_manager.online_players = {}
    mock_manager.player_websockets = {}
    del mock_manager.mark_player_seen  # Cause AttributeError

    with patch(
        "server.realtime.player_presence_tracker.get_player_position",
        return_value="standing",
    ):
        with patch(
            "server.realtime.player_presence_tracker.extract_player_name",
            return_value="TestPlayer",
        ):
            with patch("server.realtime.player_presence_tracker.logger") as mock_logger:
                await track_player_connected_impl(player_id, mock_player, "websocket", mock_manager)

                mock_logger.error.assert_called_once()


@pytest.mark.asyncio
async def test_broadcast_connection_message_impl():
    """Test broadcast_connection_message_impl() handles broadcast."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    mock_player.current_room_id = "room_123"
    mock_manager = MagicMock()
    mock_manager.async_persistence = MagicMock()
    mock_room = MagicMock()
    mock_room.id = "room_123"
    mock_manager.async_persistence.get_room_by_id = MagicMock(return_value=mock_room)

    with patch("server.realtime.player_presence_tracker.logger") as mock_logger:
        await broadcast_connection_message_impl(player_id, mock_player, mock_manager)

        mock_logger.debug.assert_called_once()


@pytest.mark.asyncio
async def test_broadcast_connection_message_impl_no_room():
    """Test broadcast_connection_message_impl() handles no room."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    del mock_player.current_room_id
    mock_manager = MagicMock()
    mock_manager.async_persistence = None

    with patch("server.realtime.player_presence_tracker.logger") as mock_logger:
        await broadcast_connection_message_impl(player_id, mock_player, mock_manager)

        # Should not log debug when no room_id
        mock_logger.debug.assert_not_called()


@pytest.mark.asyncio
async def test_broadcast_connection_message_impl_error():
    """Test broadcast_connection_message_impl() handles errors."""
    player_id = uuid.uuid4()
    mock_player = MagicMock()
    mock_player.current_room_id = "room_123"
    mock_manager = MagicMock()
    mock_manager.async_persistence = MagicMock()
    mock_manager.async_persistence.get_room_by_id = MagicMock(side_effect=DatabaseError("DB error"))

    with patch("server.realtime.player_presence_tracker.logger") as mock_logger:
        await broadcast_connection_message_impl(player_id, mock_player, mock_manager)

        mock_logger.error.assert_called_once()


def test_should_skip_disconnect_has_websocket():
    """Test _should_skip_disconnect() returns True when player has websocket."""
    player_id = uuid.uuid4()
    mock_manager = MagicMock()
    mock_manager.has_websocket_connection = MagicMock(return_value=True)

    with patch("server.realtime.player_presence_tracker.logger") as mock_logger:
        result = _should_skip_disconnect(player_id, mock_manager, "websocket")

        assert result is True
        mock_logger.info.assert_called_once()


def test_should_skip_disconnect_no_websocket():
    """Test _should_skip_disconnect() returns False when player has no websocket."""
    player_id = uuid.uuid4()
    mock_manager = MagicMock()
    mock_manager.has_websocket_connection = MagicMock(return_value=False)

    result = _should_skip_disconnect(player_id, mock_manager, "websocket")

    assert result is False


def test_should_skip_disconnect_no_connection_type():
    """Test _should_skip_disconnect() returns False when connection_type is None."""
    player_id = uuid.uuid4()
    mock_manager = MagicMock()
    mock_manager.has_websocket_connection = MagicMock(return_value=True)

    result = _should_skip_disconnect(player_id, mock_manager, None)

    assert result is False


@pytest.mark.asyncio
async def test_acquire_disconnect_lock_success():
    """Test _acquire_disconnect_lock() acquires lock successfully."""
    player_id = uuid.uuid4()
    mock_manager = MagicMock()
    mock_manager.disconnecting_players = set()
    mock_manager.disconnect_lock = AsyncMock()
    mock_manager.disconnect_lock.__aenter__ = AsyncMock(return_value=None)
    mock_manager.disconnect_lock.__aexit__ = AsyncMock(return_value=None)

    with patch("server.realtime.player_presence_tracker.logger") as mock_logger:
        result = await _acquire_disconnect_lock(player_id, mock_manager)

        assert result is True
        assert player_id in mock_manager.disconnecting_players
        mock_logger.debug.assert_called_once()


@pytest.mark.asyncio
async def test_acquire_disconnect_lock_already_disconnecting():
    """Test _acquire_disconnect_lock() clears stuck player and succeeds."""
    player_id = uuid.uuid4()
    mock_manager = MagicMock()
    mock_manager.disconnecting_players = {player_id}  # Stuck in disconnecting
    mock_manager.disconnect_lock = AsyncMock()
    mock_manager.disconnect_lock.__aenter__ = AsyncMock(return_value=None)
    mock_manager.disconnect_lock.__aexit__ = AsyncMock(return_value=None)

    with patch("server.realtime.player_presence_tracker.logger") as mock_logger:
        result = await _acquire_disconnect_lock(player_id, mock_manager)

        # The function clears stuck players first, then acquires lock successfully
        assert result is True
        mock_logger.warning.assert_called_once()  # Should log about stuck player
        mock_logger.debug.assert_called()  # Should log about marking as disconnecting


@pytest.mark.asyncio
async def test_acquire_disconnect_lock_stuck_player():
    """Test _acquire_disconnect_lock() clears stuck player."""
    player_id = uuid.uuid4()
    mock_manager = MagicMock()
    mock_manager.disconnecting_players = {player_id}  # Stuck in disconnecting
    mock_manager.disconnect_lock = AsyncMock()
    mock_manager.disconnect_lock.__aenter__ = AsyncMock(return_value=None)
    mock_manager.disconnect_lock.__aexit__ = AsyncMock(return_value=None)

    with patch("server.realtime.player_presence_tracker.logger") as mock_logger:
        result = await _acquire_disconnect_lock(player_id, mock_manager)

        # Should clear stuck player and then acquire lock
        assert result is True
        mock_logger.warning.assert_called_once()


@pytest.mark.asyncio
async def test_track_player_disconnected_impl_success():
    """Test track_player_disconnected_impl() tracks disconnection successfully."""
    player_id = uuid.uuid4()
    mock_manager = MagicMock()
    mock_manager.has_websocket_connection = MagicMock(return_value=False)
    mock_manager.disconnecting_players = set()
    mock_manager.disconnect_lock = AsyncMock()
    mock_manager.disconnect_lock.__aenter__ = AsyncMock(return_value=None)
    mock_manager.disconnect_lock.__aexit__ = AsyncMock(return_value=None)
    # Mark as intentional so handle_player_disconnect_broadcast is called
    mock_manager.intentional_disconnects = {player_id}
    mock_player = MagicMock()
    mock_player.current_room_id = "room_123"
    # Accessing protected members is necessary to mock the methods used by player_presence_tracker implementation
    mock_manager._get_player = AsyncMock(return_value=mock_player)  # pylint: disable=protected-access  # Reason: Accessing protected members is necessary to mock the methods used by player_presence_tracker implementation
    mock_manager._cleanup_ghost_players = MagicMock()  # pylint: disable=protected-access  # Reason: Accessing protected members is necessary to mock the methods used by player_presence_tracker implementation

    with patch(
        "server.realtime.player_presence_tracker._should_skip_disconnect",
        return_value=False,
    ):
        with patch(
            "server.realtime.player_presence_tracker._acquire_disconnect_lock",
            return_value=True,
        ):
            with patch(
                "server.realtime.player_presence_tracker._collect_disconnect_keys",
                return_value=([], []),
            ):
                with patch(
                    "server.realtime.player_presence_tracker.handle_player_disconnect_broadcast"
                ) as mock_broadcast:
                    with patch(
                        "server.realtime.player_presence_tracker._remove_player_from_online_tracking"
                    ) as mock_remove:
                        with patch(
                            "server.realtime.player_presence_tracker._cleanup_player_references"
                        ) as mock_cleanup:
                            with patch(
                                "server.realtime.player_presence_tracker.extract_player_name",
                                return_value="TestPlayer",
                            ):
                                with patch("server.realtime.player_presence_tracker.logger") as mock_logger:
                                    await track_player_disconnected_impl(player_id, mock_manager, "websocket")

                                    mock_broadcast.assert_called_once()
                                    mock_remove.assert_called_once()
                                    mock_cleanup.assert_called_once()
                                    # Accessing protected member is necessary to verify the method was called
                                    mock_manager._cleanup_ghost_players.assert_called_once()  # pylint: disable=protected-access  # Reason: Accessing protected member is necessary to verify the method was called
                                    # Check for intentional disconnect log message
                                    assert any(
                                        "intentional" in str(call).lower() or "disconnected" in str(call).lower()
                                        for call in mock_logger.info.call_args_list
                                    )
                                    # Player should be removed from disconnecting_players in finally block
                                    assert player_id not in mock_manager.disconnecting_players


@pytest.mark.asyncio
async def test_track_player_disconnected_impl_skip_disconnect():
    """Test track_player_disconnected_impl() skips when player has connections."""
    player_id = uuid.uuid4()
    mock_manager = MagicMock()
    mock_manager.has_websocket_connection = MagicMock(return_value=True)

    with patch(
        "server.realtime.player_presence_tracker._should_skip_disconnect",
        return_value=True,
    ):
        await track_player_disconnected_impl(player_id, mock_manager, "websocket")

        # Should return early, no further processing


@pytest.mark.asyncio
async def test_track_player_disconnected_impl_no_lock():
    """Test track_player_disconnected_impl() returns early if lock not acquired."""
    player_id = uuid.uuid4()
    mock_manager = MagicMock()
    mock_manager.has_websocket_connection = MagicMock(return_value=False)
    mock_manager.disconnecting_players = {player_id}  # Already disconnecting
    mock_manager.disconnect_lock = AsyncMock()
    mock_manager.disconnect_lock.__aenter__ = AsyncMock(return_value=None)
    mock_manager.disconnect_lock.__aexit__ = AsyncMock(return_value=None)

    with patch(
        "server.realtime.player_presence_tracker._acquire_disconnect_lock",
        return_value=False,
    ):
        await track_player_disconnected_impl(player_id, mock_manager, "websocket")

        # Should return early, no further processing


@pytest.mark.asyncio
async def test_track_player_disconnected_impl_no_player():
    """Test track_player_disconnected_impl() handles player not found."""
    player_id = uuid.uuid4()
    mock_manager = MagicMock()
    mock_manager.has_websocket_connection = MagicMock(return_value=False)
    mock_manager.disconnecting_players = set()
    mock_manager.disconnect_lock = AsyncMock()
    mock_manager.disconnect_lock.__aenter__ = AsyncMock(return_value=None)
    mock_manager.disconnect_lock.__aexit__ = AsyncMock(return_value=None)
    # Mark as intentional so handle_player_disconnect_broadcast is called
    mock_manager.intentional_disconnects = {player_id}
    # Accessing protected members is necessary to mock the methods used by player_presence_tracker implementation
    mock_manager._get_player = AsyncMock(return_value=None)  # pylint: disable=protected-access  # Reason: Accessing protected members is necessary to mock the methods used by player_presence_tracker implementation
    mock_manager._cleanup_ghost_players = MagicMock()  # pylint: disable=protected-access  # Reason: Accessing protected members is necessary to mock the methods used by player_presence_tracker implementation

    with patch(
        "server.realtime.player_presence_tracker._should_skip_disconnect",
        return_value=False,
    ):
        with patch(
            "server.realtime.player_presence_tracker._acquire_disconnect_lock",
            return_value=True,
        ):
            with patch(
                "server.realtime.player_presence_tracker._collect_disconnect_keys",
                return_value=([], []),
            ):
                with patch(
                    "server.realtime.player_presence_tracker.handle_player_disconnect_broadcast"
                ) as mock_broadcast:
                    with patch("server.realtime.player_presence_tracker._remove_player_from_online_tracking"):
                        with patch("server.realtime.player_presence_tracker._cleanup_player_references"):
                            with patch(
                                "server.realtime.player_presence_tracker.extract_player_name",
                                return_value="Unknown Player",
                            ):
                                await track_player_disconnected_impl(player_id, mock_manager, "websocket")

                                # Should still process disconnect even without player
                                mock_broadcast.assert_called_once()
                                assert player_id not in mock_manager.disconnecting_players


@pytest.mark.asyncio
async def test_track_player_disconnected_impl_error():
    """Test track_player_disconnected_impl() handles errors."""
    player_id = uuid.uuid4()
    mock_manager = MagicMock()
    mock_manager.has_websocket_connection = MagicMock(return_value=False)
    mock_manager.disconnecting_players = set()
    mock_manager.disconnect_lock = AsyncMock()
    mock_manager.disconnect_lock.__aenter__ = AsyncMock(return_value=None)
    mock_manager.disconnect_lock.__aexit__ = AsyncMock(return_value=None)
    # Mark as intentional so _get_player is called and exception is raised
    mock_manager.intentional_disconnects = {player_id}
    # Accessing protected members is necessary to mock the methods used by player_presence_tracker implementation
    mock_manager._get_player = AsyncMock(side_effect=DatabaseError("DB error"))  # pylint: disable=protected-access  # Reason: Accessing protected members is necessary to mock the methods used by player_presence_tracker implementation
    mock_manager._cleanup_ghost_players = MagicMock()  # pylint: disable=protected-access  # Reason: Accessing protected members is necessary to mock the methods used by player_presence_tracker implementation

    with patch("server.realtime.player_presence_tracker.logger") as mock_logger:
        with patch(
            "server.realtime.player_presence_tracker._should_skip_disconnect",
            return_value=False,
        ):
            with patch(
                "server.realtime.player_presence_tracker._acquire_disconnect_lock",
                return_value=True,
            ):
                await track_player_disconnected_impl(player_id, mock_manager, "websocket")

                mock_logger.error.assert_called_once()
                # Player should still be removed from disconnecting_players in finally block
                assert player_id not in mock_manager.disconnecting_players


@pytest.mark.asyncio
async def test_track_player_disconnected_impl_finally_cleanup():
    """Test track_player_disconnected_impl() always removes from disconnecting_players in finally."""
    player_id = uuid.uuid4()
    mock_manager = MagicMock()
    mock_manager.has_websocket_connection = MagicMock(return_value=False)
    mock_manager.disconnecting_players = set()
    mock_manager.disconnect_lock = AsyncMock()
    mock_manager.disconnect_lock.__aenter__ = AsyncMock(return_value=None)
    mock_manager.disconnect_lock.__aexit__ = AsyncMock(return_value=None)
    # Mark as intentional so _get_player is called
    mock_manager.intentional_disconnects = {player_id}
    # Raise DatabaseError which is caught, but finally block should still execute
    # Accessing protected members is necessary to mock the methods used by player_presence_tracker implementation
    mock_manager._get_player = AsyncMock(side_effect=DatabaseError("Test error"))  # pylint: disable=protected-access  # Reason: Accessing protected members is necessary to mock the methods used by player_presence_tracker implementation
    mock_manager._cleanup_ghost_players = MagicMock()  # pylint: disable=protected-access  # Reason: Accessing protected members is necessary to mock the methods used by player_presence_tracker implementation

    # The function will add player to disconnecting_players in _acquire_disconnect_lock
    # Then raise exception (which is caught), then finally block removes it
    async def mock_acquire_lock(pid, mgr):
        mgr.disconnecting_players.add(pid)
        return True

    with patch(
        "server.realtime.player_presence_tracker._should_skip_disconnect",
        return_value=False,
    ):
        with patch(
            "server.realtime.player_presence_tracker._acquire_disconnect_lock",
            side_effect=mock_acquire_lock,
        ):
            with patch(
                "server.realtime.player_presence_tracker._collect_disconnect_keys",
                return_value=([], []),
            ):
                # Exception is caught internally, but finally block should still execute
                await track_player_disconnected_impl(player_id, mock_manager, "websocket")

                # Even with error, finally block should remove player
                assert player_id not in mock_manager.disconnecting_players


BEDROOM_ID = "earth_arkhamcity_sanitarium_room_tutorial_bedroom_001"
FOYER_ID = "earth_arkhamcity_sanitarium_room_foyer_001"


def _template_bedroom() -> Room:
    return Room(
        {
            "id": BEDROOM_ID,
            "attributes": {"instance_template_id": TUTORIAL_TEMPLATE_ID, "instance_exit_room_id": FOYER_ID},
        }
    )


def _foyer() -> Room:
    return Room({"id": FOYER_ID, "attributes": {}})


def _manager_with(
    instance_manager: InstanceManager,
    rooms: dict[str, Room],
    save_player: AsyncMock,
    content: MagicMock | None = None,
    quests: object | None = None,
    player_registry: PlayerRegistry | None = None,
) -> MagicMock:
    manager = MagicMock()
    manager.configure_mock(
        **{
            "async_persistence.get_room_by_id": MagicMock(side_effect=rooms.get),
            "async_persistence.save_player": save_player,
            "app.state.container.instance_manager": instance_manager,
            "app.state.container.instance_content_service": content,
            "app.state.container.quest_service": quests,
            "app.state.container.player_registry": player_registry,
        }
    )
    return manager


def _row_changes(db: FakeDatabase) -> list[dict[str, object]]:
    """The players-row columns each ``update_player_row`` call wrote, in order."""
    return [cast(dict[str, object], json.loads(str(p["changes"]))) for p in db.executed if p and "changes" in p]


@pytest.mark.asyncio
async def test_tutorial_reentry_gives_stranded_player_a_fresh_instance():
    """A player saved in the template room with no instance goes back through a fresh tutorial."""
    rooms = {BEDROOM_ID: _template_bedroom(), FOYER_ID: _foyer()}
    instance_manager = InstanceManager(room_cache=rooms)
    save_player = AsyncMock()
    player_id = uuid.uuid4()
    db = FakeDatabase()
    registry = PlayerRegistry(db.session, loader=FakeLoader({player_id: raw_row(player_id)}))
    manager = _manager_with(instance_manager, rooms, save_player, player_registry=registry)
    player = PlayerSnapshot(
        user_id="u", player_id=str(player_id), name="Stranded", current_room_id=BEDROOM_ID, tutorial_instance_id=None
    )

    room_id = await _resolve_room_id_for_tutorial_reconnect(player, manager)

    assert room_id is not None
    assert room_id.startswith("instance_")
    assert room_id.endswith(BEDROOM_ID)
    assert player.tutorial_instance_id is not None
    assert instance_manager.get_instance(player.tutorial_instance_id) is not None
    assert player.current_room_id == room_id
    # ADR-029 step 8a: the room and the new instance are one registry unit, not a save of the whole copy.
    save_player.assert_not_awaited()
    assert _row_changes(db) == [{"current_room_id": room_id, "tutorial_instance_id": player.tutorial_instance_id}]
    placed = registry.peek(player_id)
    assert placed is not None and placed.row.current_room_id == room_id


START_ID = "earth_demo_zone_room_square_001"
WALK_ID = "earth_demo_zone_room_walk_001"


def _two_room_tutorial() -> dict[str, Room]:
    """A two-room tutorial template whose entry room (start) is deliberately second in cache order."""
    attributes: dict[str, object] = {"instance_template_id": TUTORIAL_TEMPLATE_ID, "instance_exit_room_id": FOYER_ID}
    return {
        WALK_ID: Room({"id": WALK_ID, "attributes": dict(attributes)}),
        START_ID: Room({"id": START_ID, "attributes": {**attributes, "instance_start": True}}),
        FOYER_ID: _foyer(),
    }


class _RecordingQuests:
    """Records the quest resets a fresh-instance restart asks for."""

    calls: list[list[str]]

    def __init__(self) -> None:
        self.calls = []

    async def reset_offered_quests(self, _player_id: uuid.UUID, room_ids: Iterable[str]) -> list[str]:
        self.calls.append(list(room_ids))
        return []


def _content() -> tuple[MagicMock, AsyncMock]:
    populate: AsyncMock = AsyncMock()
    content: MagicMock = MagicMock()
    content.populate = populate
    return content, populate


@pytest.mark.asyncio
async def test_live_instance_keeps_the_players_room_when_it_is_inside_it():
    """A grace-period reconnect resumes where the player was, not at the instance start."""
    rooms = _two_room_tutorial()
    instance_manager = InstanceManager(room_cache=rooms)
    instance = instance_manager.create_instance(TUTORIAL_TEMPLATE_ID, uuid.uuid4())
    walk_room = f"{instance.instance_id}_{WALK_ID}"
    save_player = AsyncMock()
    content, populate = _content()
    manager = _manager_with(instance_manager, rooms, save_player, content)
    player = PlayerSnapshot(
        user_id="u",
        player_id=str(uuid.uuid4()),
        name="Walker",
        current_room_id=walk_room,
        tutorial_instance_id=instance.instance_id,
    )

    assert await _resolve_room_id_for_tutorial_reconnect(player, manager) == walk_room

    assert player.current_room_id == walk_room
    assert player.tutorial_instance_id == instance.instance_id
    populate.assert_not_awaited()  # the instance is already populated
    save_player.assert_not_awaited()


@pytest.mark.asyncio
async def test_live_instance_places_a_player_whose_room_is_elsewhere_at_the_instance_start():
    rooms = _two_room_tutorial()
    instance_manager = InstanceManager(room_cache=rooms)
    instance = instance_manager.create_instance(TUTORIAL_TEMPLATE_ID, uuid.uuid4())
    manager = _manager_with(instance_manager, rooms, AsyncMock())
    player = PlayerSnapshot(
        user_id="u",
        player_id=str(uuid.uuid4()),
        name="Lost",
        current_room_id=FOYER_ID,
        tutorial_instance_id=instance.instance_id,
    )

    assert await _resolve_room_id_for_tutorial_reconnect(player, manager) == f"{instance.instance_id}_{START_ID}"


@pytest.mark.asyncio
async def test_lost_instance_is_replaced_populated_and_its_leftovers_are_cleared():
    """After a restart the old instance is gone: the player gets a fresh, populated one and loses its plot items."""
    rooms = _two_room_tutorial()
    instance_manager = InstanceManager(room_cache=rooms)
    content, populate = _content()
    quests = _RecordingQuests()
    carried: list[dict[str, object]] = [
        {
            "item_id": "jade_amulet",
            "item_name": "Jade Amulet",
            "slot_type": "inventory",
            "quantity": 1,
            "flags": [INSTANCE_BOUND_FLAG],
        },
        {"item_id": "lantern", "item_name": "Lantern", "slot_type": "inventory", "quantity": 1},
    ]
    db = FakeDatabase()

    async def load(_session: DbSession, pid: uuid.UUID) -> PlayerAggregate:
        return aggregate(raw_row(pid, inventory=json.dumps(carried)))

    save_player = AsyncMock()
    manager = _manager_with(
        instance_manager, rooms, save_player, content, quests, PlayerRegistry(db.session, loader=load)
    )
    player = PlayerSnapshot(
        user_id="u",
        player_id=str(uuid.uuid4()),
        name="Restarted",
        current_room_id="instance_gone_" + START_ID,
        tutorial_instance_id="instance_gone",
    )
    player.set_stats({"current_dp": 1, "max_dp": 100, "corruption": 2})
    player.set_inventory(carried)

    with (
        patch("server.game.instance_state._reset_dp_and_lucidity", new=AsyncMock()) as reset_lucidity,
        patch(
            "server.realtime.player_presence_tracker.clear_instance_scoped_effects", new=AsyncMock(return_value=1)
        ) as clear_effects,
    ):
        room_id = await _resolve_room_id_for_tutorial_reconnect(player, manager)

    assert room_id is not None and room_id.endswith(START_ID)
    clear_effects.assert_awaited_once()  # the lost run's drain goes too
    assert clear_effects.await_args is not None and clear_effects.await_args.args[1] == uuid.UUID(str(player.player_id))
    assert player.tutorial_instance_id != "instance_gone"
    fresh = instance_manager.get_instance(cast(str, player.tutorial_instance_id))
    assert fresh is not None
    populate.assert_awaited_once_with(fresh)
    # ADR-029 step 8a: placed through the registry (no full-row save); step 4c-i: the plot item is stripped through
    # it too, then mirrored onto this copy.
    save_player.assert_not_awaited()
    assert {"current_room_id": room_id, "tutorial_instance_id": player.tutorial_instance_id} in _row_changes(db)
    write = db.last_inventory_write()
    assert write is not None
    committed = cast(list[dict[str, object]], json.loads(str(write["inventory_json"])))
    assert [stack["item_id"] for stack in committed] == ["lantern"]
    assert [stack["item_id"] for stack in player.get_inventory()] == ["lantern"]
    # The run starts over: full DP, starting lucidity, the template's (stable) rooms' quests reset; corruption stays.
    assert player.get_stats()["current_dp"] == 100
    assert player.get_stats()["corruption"] == 2
    reset_lucidity.assert_awaited_once()
    assert [set(rooms_reset) for rooms_reset in quests.calls] == [{START_ID, WALK_ID}]


@pytest.mark.asyncio
async def test_new_character_gets_a_populated_instance_and_keeps_their_belongings():
    """A pending marker means no instance existed yet: nothing to clear, but the new instance is populated."""
    rooms = _two_room_tutorial()
    instance_manager = InstanceManager(room_cache=rooms)
    content, populate = _content()
    quests = _RecordingQuests()
    manager = _manager_with(instance_manager, rooms, AsyncMock(), content, quests)
    player = PlayerSnapshot(
        user_id="u",
        player_id=str(uuid.uuid4()),
        name="Newcomer",
        current_room_id=FOYER_ID,
        tutorial_instance_id=PENDING_INSTANCE_ID,
    )
    player.set_stats({"current_dp": 40, "max_dp": 100})
    player.set_inventory([{"item_id": "jade_amulet", "flags": [INSTANCE_BOUND_FLAG]}])

    room_id = await _resolve_room_id_for_tutorial_reconnect(player, manager)

    assert room_id is not None and room_id.endswith(START_ID)
    assert player.tutorial_instance_id != PENDING_INSTANCE_ID
    populate.assert_awaited_once()
    assert len(player.get_inventory()) == 1  # not a restart: nothing from a previous run to clear
    assert player.get_stats()["current_dp"] == 40  # ...nor DP, lucidity or quests to reset
    assert not quests.calls


@pytest.mark.asyncio
async def test_a_fresh_instance_still_works_without_a_content_service():
    rooms = _two_room_tutorial()
    manager = _manager_with(InstanceManager(room_cache=rooms), rooms, AsyncMock(), None)
    player = PlayerSnapshot(
        user_id="u",
        player_id=str(uuid.uuid4()),
        name="Plain",
        current_room_id=FOYER_ID,
        tutorial_instance_id=PENDING_INSTANCE_ID,
    )

    room_id = await _resolve_room_id_for_tutorial_reconnect(player, manager)

    assert room_id is not None and room_id.endswith(START_ID)


@pytest.mark.asyncio
async def test_tutorial_reentry_ignores_players_outside_templates():
    """No instance and an ordinary saved room: normal room resolution applies."""
    rooms = {BEDROOM_ID: _template_bedroom(), FOYER_ID: _foyer()}
    manager = _manager_with(InstanceManager(room_cache=rooms), rooms, AsyncMock())
    player = PlayerSnapshot(
        user_id="u", player_id=str(uuid.uuid4()), name="Visitor", current_room_id=FOYER_ID, tutorial_instance_id=None
    )

    assert await _resolve_room_id_for_tutorial_reconnect(player, manager) is None
