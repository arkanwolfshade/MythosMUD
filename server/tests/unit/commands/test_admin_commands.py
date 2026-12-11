"""
Unit tests for admin command handlers.

Tests the admin command handler functions.
"""

# pyright: reportPrivateUsage=false

import uuid
from dataclasses import dataclass
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, Mock, patch

import pytest

from server.commands.admin_commands import (
    _build_admin_status_message,
    _compute_admin_status,
    _resolve_admin_status_player,
    handle_add_admin_command,
    handle_admin_command,
    handle_mute_command,
    handle_mute_global_command,
    handle_mutes_command,
    handle_unmute_command,
    handle_unmute_global_command,
)
from server.commands.admin_teleport_commands import handle_goto_command, handle_teleport_command
from server.constants.message_category import MessageCategory


@pytest.mark.asyncio
async def test_handle_admin_command_status():
    """Test handle_admin_command() with status subcommand."""
    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_player_service = AsyncMock()
    mock_player = MagicMock()
    mock_player.name = "TestPlayer"
    mock_player.id = uuid.uuid4()
    mock_player.is_admin = True
    mock_player_service.resolve_player_name = AsyncMock(return_value=mock_player)
    mock_state.player_service = mock_player_service
    mock_user_manager = MagicMock()
    mock_user_manager.is_admin = AsyncMock(return_value=True)
    mock_state.user_manager = mock_user_manager
    mock_app.state = mock_state
    mock_request.app = mock_app

    result = await handle_admin_command(
        {"subcommand": "status"}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer"
    )

    assert "result" in result
    assert "ADMIN STATUS" in result["result"]


@pytest.mark.asyncio
async def test_handle_admin_command_time():
    """Test handle_admin_command() with time subcommand."""
    from datetime import UTC, datetime

    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_chronicle = MagicMock()
    mock_components = MagicMock()
    mock_components.daypart = "afternoon"
    mock_components.season = "autumn"
    mock_mythos_dt = datetime(1926, 10, 31, 14, 30, 0, tzinfo=UTC)
    mock_chronicle.get_current_mythos_datetime = Mock(return_value=mock_mythos_dt)
    mock_chronicle.get_calendar_components = Mock(return_value=mock_components)
    mock_state.holiday_service = None
    mock_app.state = mock_state
    mock_request.app = mock_app

    with patch("server.commands.admin_commands.get_mythos_chronicle", return_value=mock_chronicle):
        result = await handle_admin_command(
            {"subcommand": "time"}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer"
        )

    assert "result" in result
    assert "Mythos time" in result["result"]


@pytest.mark.asyncio
async def test_handle_admin_command_unknown():
    """Test handle_admin_command() with unknown subcommand."""
    result = await handle_admin_command(
        {"subcommand": "unknown"}, {"name": "TestPlayer"}, MagicMock(), None, "TestPlayer"
    )

    assert "result" in result
    assert "Unknown admin subcommand" in result["result"]


@pytest.mark.asyncio
async def test_handle_admin_command_hallucinate_dispatches_to_handler():
    """#714: the 'hallucinate' subcommand routes to _handle_admin_hallucinate_command."""
    with patch(
        "server.commands.admin_commands._handle_admin_hallucinate_command",
        AsyncMock(return_value={"result": "Forced 'phantom' hallucination on Alice."}),
    ) as mock_handler:
        result = await handle_admin_command(
            {"subcommand": "hallucinate", "target_player": "Alice", "hallucination_type": "phantom"},
            {"name": "TestPlayer"},
            MagicMock(),
            None,
            "TestPlayer",
        )

    mock_handler.assert_awaited_once()
    assert "Forced 'phantom' hallucination on Alice." in result["result"]


@pytest.mark.asyncio
async def test_handle_mute_command_no_user_manager():
    """Test handle_mute_command() when user manager is not available."""
    mock_request = MagicMock()
    mock_request.app = None

    result = await handle_mute_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer"
    )

    assert "result" in result
    assert "not available" in result["result"]


@pytest.mark.asyncio
async def test_handle_mute_command_no_target():
    """Test handle_mute_command() with no target player."""
    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_state.user_manager = MagicMock()
    mock_app.state = mock_state
    mock_request.app = mock_app

    result = await handle_mute_command({}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer")

    assert "result" in result
    assert "Usage" in result["result"]


@pytest.mark.asyncio
async def test_handle_mute_command_success():
    """Test handle_mute_command() successful execution."""
    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_user_manager = MagicMock()
    mute_player_mock = AsyncMock(return_value=True)
    mock_user_manager.mute_player = mute_player_mock
    mock_player_service = AsyncMock()
    mock_current_player = MagicMock()
    mock_current_player.id = uuid.uuid4()
    mock_target_player = MagicMock()
    mock_target_player.id = uuid.uuid4()
    mock_player_service.resolve_player_name = AsyncMock(side_effect=[mock_current_player, mock_target_player])
    mock_state.user_manager = mock_user_manager
    mock_state.player_service = mock_player_service
    mock_app.state = mock_state
    mock_request.app = mock_app

    result = await handle_mute_command(
        {"target_player": "OtherPlayer", "duration_minutes": 60},
        {"name": "TestPlayer"},
        mock_request,
        None,
        "TestPlayer",
    )

    assert "result" in result
    assert "muted" in result["result"].lower()
    mute_player_mock.assert_called_once()


@pytest.mark.asyncio
async def test_handle_unmute_command_no_user_manager():
    """Test handle_unmute_command() when user manager is not available."""
    mock_request = MagicMock()
    mock_request.app = None

    result = await handle_unmute_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer"
    )

    assert "result" in result
    assert "not available" in result["result"]


@pytest.mark.asyncio
async def test_handle_unmute_command_no_target():
    """Test handle_unmute_command() with no target player."""
    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_state.user_manager = MagicMock()
    mock_app.state = mock_state
    mock_request.app = mock_app

    result = await handle_unmute_command({}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer")

    assert "result" in result
    assert "Usage" in result["result"]


@pytest.mark.asyncio
async def test_handle_unmute_command_success():
    """Test handle_unmute_command() successful execution."""
    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_user_manager = MagicMock()
    unmute_player_mock = AsyncMock(return_value=True)
    mock_user_manager.unmute_player = unmute_player_mock
    mock_player_service = AsyncMock()
    mock_current_player = MagicMock()
    mock_current_player.id = uuid.uuid4()
    mock_target_player = MagicMock()
    mock_target_player.id = uuid.uuid4()
    mock_player_service.resolve_player_name = AsyncMock(side_effect=[mock_current_player, mock_target_player])
    mock_state.user_manager = mock_user_manager
    mock_state.player_service = mock_player_service
    mock_app.state = mock_state
    mock_request.app = mock_app

    result = await handle_unmute_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer"
    )

    assert "result" in result
    assert "unmuted" in result["result"].lower()
    unmute_player_mock.assert_called_once()


@pytest.mark.asyncio
async def test_handle_unmute_command_idempotent_when_not_muted():
    """Test handle_unmute_command() succeeds when target was not muted (E2E cleanup path)."""
    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_user_manager = MagicMock()
    mock_user_manager.unmute_player = AsyncMock(return_value=False)
    is_player_muted_mock: MagicMock = MagicMock(return_value=False)
    mock_user_manager.is_player_muted = is_player_muted_mock
    mock_player_service = AsyncMock()
    mock_current_player = MagicMock()
    mock_current_player.id = uuid.uuid4()
    mock_target_player = MagicMock()
    mock_target_player.id = uuid.uuid4()
    mock_player_service.resolve_player_name = AsyncMock(side_effect=[mock_current_player, mock_target_player])
    mock_state.user_manager = mock_user_manager
    mock_state.player_service = mock_player_service
    mock_app.state = mock_state
    mock_request.app = mock_app

    result = await handle_unmute_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer"
    )

    assert result["result"] == "You have unmuted OtherPlayer."
    is_player_muted_mock.assert_called_once()


@pytest.mark.asyncio
async def test_handle_mute_global_command_no_user_manager():
    """Test handle_mute_global_command() when user manager is not available."""
    mock_request = MagicMock()
    mock_request.app = None

    result = await handle_mute_global_command({}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer")

    assert "result" in result
    assert "not available" in result["result"]


@dataclass(frozen=True)
class _ResolvedPlayer:
    """What resolve_player_name returns, as far as the global-mute flow reads it."""

    id: uuid.UUID
    is_admin: bool


_GlobalMuteRig = tuple[SimpleNamespace, AsyncMock, AsyncMock, uuid.UUID, uuid.UUID]


def _global_mute_request(*, admin: bool = True) -> _GlobalMuteRig:
    """(request, mute_global, unmute_global, admin_id, target_id).

    app.state carries an async user_manager and a player_service resolving the admin, then the target.
    """
    mute_global = AsyncMock(return_value=True)
    unmute_global = AsyncMock(return_value=True)
    admin_id = uuid.uuid4()
    target_id = uuid.uuid4()
    resolve = AsyncMock(side_effect=[_ResolvedPlayer(admin_id, admin), _ResolvedPlayer(target_id, False)])
    state = SimpleNamespace(
        user_manager=SimpleNamespace(mute_global=mute_global, unmute_global=unmute_global),
        player_service=SimpleNamespace(resolve_player_name=resolve),
    )
    return SimpleNamespace(app=SimpleNamespace(state=state)), mute_global, unmute_global, admin_id, target_id


@pytest.mark.asyncio
async def test_handle_mute_global_command_success():
    """mute_global passes muter, target, duration and reason through (it used to pass only a name)."""
    request, mute_global, _unmute_global, admin_id, target_id = _global_mute_request()

    result = await handle_mute_global_command(
        {"target_player": "OtherPlayer", "duration_minutes": 30, "reason": "spam"},
        {"name": "TestPlayer"},
        request,
        None,
        "TestPlayer",
    )

    assert result["result"] == "You have globally muted OtherPlayer for 30 minutes."
    mute_global.assert_awaited_once_with(str(admin_id), "TestPlayer", str(target_id), "OtherPlayer", 30, "spam")


@pytest.mark.asyncio
async def test_handle_mute_global_command_requires_admin():
    """A non-admin cannot globally mute anyone."""
    request, mute_global, _unmute_global, _admin_id, _target_id = _global_mute_request(admin=False)

    result = await handle_mute_global_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, request, None, "TestPlayer"
    )

    assert "permission" in result["result"]
    mute_global.assert_not_awaited()


@pytest.mark.asyncio
async def test_handle_mute_global_command_no_target():
    """mute_global without a target shows usage."""
    request, _mute_global, _unmute_global, _admin_id, _target_id = _global_mute_request()

    result = await handle_mute_global_command({}, {"name": "TestPlayer"}, request, None, "TestPlayer")

    assert result["result"].startswith("Usage: mute_global")


@pytest.mark.asyncio
async def test_handle_unmute_global_command_no_user_manager():
    """Test handle_unmute_global_command() when user manager is not available."""
    mock_request = MagicMock()
    mock_request.app = None

    result = await handle_unmute_global_command({}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer")

    assert "result" in result
    assert "not available" in result["result"]


@pytest.mark.asyncio
async def test_handle_unmute_global_command_success():
    """unmute_global resolves both players and removes the mute."""
    request, _mute_global, unmute_global, admin_id, target_id = _global_mute_request()

    result = await handle_unmute_global_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, request, None, "TestPlayer"
    )

    assert result["result"] == "You have globally unmuted OtherPlayer."
    unmute_global.assert_awaited_once_with(str(admin_id), "TestPlayer", str(target_id), "OtherPlayer")


@pytest.mark.asyncio
async def test_handle_unmute_global_command_not_muted():
    """unmute_global on someone without a global mute says so."""
    request, _mute_global, unmute_global, _admin_id, _target_id = _global_mute_request()
    unmute_global.return_value = False

    result = await handle_unmute_global_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, request, None, "TestPlayer"
    )

    assert result["result"] == "OtherPlayer is not globally muted."


@pytest.mark.asyncio
async def test_handle_add_admin_command_no_user_manager():
    """Test handle_add_admin_command() when user manager is not available."""
    mock_request = MagicMock()
    mock_request.app = None

    result = await handle_add_admin_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer"
    )

    assert "result" in result
    assert "not available" in result["result"]


def _add_admin_request(*, caller_is_admin: bool, target: MagicMock | None) -> tuple[SimpleNamespace, AsyncMock]:
    """A request whose services answer like the real ones: `is_admin` and `add_admin` are coroutines."""
    caller = MagicMock(id=uuid.uuid4())
    player_service = AsyncMock()
    player_service.resolve_player_name = AsyncMock(side_effect=[caller, target])
    add_admin: AsyncMock = AsyncMock(return_value=True)
    user_manager = MagicMock()
    user_manager.is_admin = AsyncMock(return_value=caller_is_admin)
    user_manager.add_admin = add_admin
    state = SimpleNamespace(user_manager=user_manager, player_service=player_service)
    return SimpleNamespace(app=SimpleNamespace(state=state)), add_admin


@pytest.mark.asyncio
async def test_handle_add_admin_command_no_target():
    """Test handle_add_admin_command() with no target player."""
    request, add_admin = _add_admin_request(caller_is_admin=True, target=None)

    result = await handle_add_admin_command({}, {"name": "TestPlayer"}, request, None, "TestPlayer")

    assert "Usage" in result["result"]
    add_admin.assert_not_awaited()


@pytest.mark.asyncio
async def test_handle_add_admin_command_success():
    """An admin grants admin to the target's player id, not to the name typed."""
    target_id = uuid.uuid4()
    request, add_admin = _add_admin_request(caller_is_admin=True, target=MagicMock(id=target_id))

    result = await handle_add_admin_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, request, None, "TestPlayer"
    )

    assert "granted administrator privileges" in result["result"]
    add_admin.assert_awaited_once_with(target_id, "OtherPlayer")


@pytest.mark.asyncio
async def test_handle_add_admin_command_refuses_a_non_admin():
    """Anyone could once run add_admin; only an administrator may grant administrator privileges."""
    request, add_admin = _add_admin_request(caller_is_admin=False, target=MagicMock(id=uuid.uuid4()))

    result = await handle_add_admin_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, request, None, "TestPlayer"
    )

    assert "permission" in result["result"]
    add_admin.assert_not_awaited()


@pytest.mark.asyncio
async def test_handle_add_admin_command_unknown_target():
    request, add_admin = _add_admin_request(caller_is_admin=True, target=None)

    result = await handle_add_admin_command(
        {"target_player": "Nobody"}, {"name": "TestPlayer"}, request, None, "TestPlayer"
    )

    assert "not found" in result["result"]
    add_admin.assert_not_awaited()


@pytest.mark.asyncio
async def test_handle_add_admin_command_reports_a_refused_grant():
    request, add_admin = _add_admin_request(caller_is_admin=True, target=MagicMock(id=uuid.uuid4()))
    add_admin.return_value = False

    result = await handle_add_admin_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, request, None, "TestPlayer"
    )

    assert "Failed to grant" in result["result"]


@pytest.mark.asyncio
async def test_handle_mutes_command_no_user_manager():
    """Test handle_mutes_command() when user manager is not available."""
    mock_request = MagicMock()
    mock_request.app = None

    result = await handle_mutes_command({}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer")

    assert "result" in result
    assert "not available" in result["result"]


@pytest.mark.asyncio
async def test_handle_mutes_command_success():
    """Test handle_mutes_command() successful execution."""
    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_user_manager = MagicMock()
    get_player_mutes_mock: MagicMock = MagicMock(return_value={})
    mock_user_manager.get_player_mutes = get_player_mutes_mock
    mock_player_service = AsyncMock()
    mock_current_player = MagicMock()
    mock_current_player.id = uuid.uuid4()
    mock_player_service.resolve_player_name = AsyncMock(return_value=mock_current_player)
    mock_state.user_manager = mock_user_manager
    mock_state.player_service = mock_player_service
    mock_app.state = mock_state
    mock_request.app = mock_app

    result = await handle_mutes_command({}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer")

    assert "result" in result
    assert "No active mutes found" in result["result"]
    get_player_mutes_mock.assert_called_once()


@pytest.mark.asyncio
async def test_handle_teleport_command_no_app():
    """Test handle_teleport_command() when app is not available."""
    mock_request = MagicMock()
    mock_request.app = None

    result = await handle_teleport_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer"
    )

    assert "result" in result
    assert "not available" in result["result"]


@pytest.mark.asyncio
async def test_handle_teleport_command_no_target():
    """Test handle_teleport_command() with no target player."""
    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_player_service = AsyncMock()
    mock_player = MagicMock()
    mock_player.is_admin = True
    mock_player_service.get_player_by_name = AsyncMock(return_value=mock_player)
    mock_state.player_service = mock_player_service
    mock_app.state = mock_state
    mock_request.app = mock_app

    with patch("server.commands.admin_teleport_commands.validate_admin_permission", return_value=True):
        result = await handle_teleport_command({}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer")

    assert "result" in result
    assert "Usage" in result["result"]


@pytest.mark.asyncio
async def test_handle_goto_command_no_app():
    """Test handle_goto_command() when app is not available."""
    mock_request = MagicMock()
    mock_request.app = None

    result = await handle_goto_command(
        {"target_room": "room_001"}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer"
    )

    assert "result" in result
    assert "not available" in result["result"]


@pytest.mark.asyncio
async def test_handle_goto_command_no_target():
    """Test handle_goto_command() with no target room."""
    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_player_service = AsyncMock()
    mock_player = MagicMock()
    mock_player.is_admin = True
    mock_player_service.get_player_by_name = AsyncMock(return_value=mock_player)
    mock_state.player_service = mock_player_service
    mock_app.state = mock_state
    mock_request.app = mock_app

    with patch("server.commands.admin_teleport_commands.validate_admin_permission", return_value=True):
        result = await handle_goto_command({}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer")

    assert "result" in result
    assert "Usage" in result["result"]


@pytest.mark.asyncio
async def test_handle_mute_command_no_player_service():
    """Test handle_mute_command() when player service is not available."""
    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_state.user_manager = MagicMock()
    mock_state.player_service = None
    mock_app.state = mock_state
    mock_request.app = mock_app

    result = await handle_mute_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer"
    )
    assert "result" in result
    assert "not available" in result["result"]


@pytest.mark.asyncio
async def test_handle_mute_command_current_player_not_found():
    """Test handle_mute_command() when current player is not found."""
    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_user_manager = MagicMock()
    mock_player_service = AsyncMock()
    mock_player_service.resolve_player_name = AsyncMock(return_value=None)
    mock_state.user_manager = mock_user_manager
    mock_state.player_service = mock_player_service
    mock_app.state = mock_state
    mock_request.app = mock_app

    result = await handle_mute_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer"
    )
    assert "result" in result
    assert "not found" in result["result"]


@pytest.mark.asyncio
async def test_handle_mute_command_target_player_not_found():
    """Test handle_mute_command() when target player is not found."""
    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_user_manager = MagicMock()
    mock_player_service = AsyncMock()
    mock_current_player = MagicMock()
    mock_current_player.id = uuid.uuid4()
    mock_player_service.resolve_player_name = AsyncMock(side_effect=[mock_current_player, None])
    mock_state.user_manager = mock_user_manager
    mock_state.player_service = mock_player_service
    mock_app.state = mock_state
    mock_request.app = mock_app

    result = await handle_mute_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer"
    )
    assert "result" in result
    assert "not found" in result["result"]


@pytest.mark.asyncio
async def test_handle_mute_command_mute_failure():
    """Test handle_mute_command() when mute operation fails."""
    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_user_manager = MagicMock()
    mock_user_manager.mute_player = AsyncMock(return_value=False)
    mock_player_service = AsyncMock()
    mock_current_player = MagicMock()
    mock_current_player.id = uuid.uuid4()
    mock_target_player = MagicMock()
    mock_target_player.id = uuid.uuid4()
    mock_player_service.resolve_player_name = AsyncMock(side_effect=[mock_current_player, mock_target_player])
    mock_state.user_manager = mock_user_manager
    mock_state.player_service = mock_player_service
    mock_app.state = mock_state
    mock_request.app = mock_app

    result = await handle_mute_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer"
    )
    assert "result" in result
    assert "failed" in result["result"].lower()


@pytest.mark.asyncio
async def test_handle_mute_command_exception():
    """Test handle_mute_command() handles exceptions."""
    from server.exceptions import DatabaseError

    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_user_manager = MagicMock()
    mock_player_service = AsyncMock()
    mock_player_service.resolve_player_name = AsyncMock(side_effect=DatabaseError("Database error"))
    mock_state.user_manager = mock_user_manager
    mock_state.player_service = mock_player_service
    mock_app.state = mock_state
    mock_request.app = mock_app

    result = await handle_mute_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer"
    )
    assert "result" in result
    assert "error" in result["result"].lower()


@pytest.mark.asyncio
async def test_handle_unmute_command_target_not_found():
    """Test handle_unmute_command() when target player is not found."""
    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_user_manager = MagicMock()
    mock_player_service = AsyncMock()
    mock_current_player = MagicMock()
    mock_current_player.id = uuid.uuid4()
    mock_player_service.resolve_player_name = AsyncMock(side_effect=[mock_current_player, None])
    mock_state.user_manager = mock_user_manager
    mock_state.player_service = mock_player_service
    mock_app.state = mock_state
    mock_request.app = mock_app

    result = await handle_unmute_command(
        {"target_player": "OtherPlayer"}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer"
    )
    assert "result" in result
    assert "not found" in result["result"]


@pytest.mark.asyncio
async def test_handle_mutes_command_with_mutes():
    """Test handle_mutes_command() when player has active mutes."""
    mock_request = MagicMock()
    mock_app = MagicMock()
    mock_state = MagicMock()
    mock_user_manager = MagicMock()
    from datetime import UTC, datetime, timedelta

    mock_mutes = [
        {
            "target_player": "Player1",
            "expires_at": (datetime.now(UTC) + timedelta(hours=1)).isoformat(),
            "reason": "Spam",
        },
        {"target_player": "Player2", "expires_at": None, "reason": "Harassment"},
    ]
    mock_user_manager.get_player_mutes = MagicMock(return_value=mock_mutes)
    mock_state.user_manager = mock_user_manager
    mock_app.state = mock_state
    mock_request.app = mock_app

    result = await handle_mutes_command({}, {"name": "TestPlayer"}, mock_request, None, "TestPlayer")
    assert "result" in result
    assert "Player1" in result["result"] or "Player2" in result["result"] or "mute" in result["result"].lower()


@pytest.mark.asyncio
class TestComputeAdminStatus:
    """_compute_admin_status: extracted from _handle_admin_status_command in issue #787.

    The single end-to-end test_handle_admin_command_status above only exercises the
    both-true path; these cover the branches that leaves untested.
    """

    async def test_database_admin_with_no_user_manager(self):
        """No user_manager means runtime status can't be checked; effective follows database."""
        player = MagicMock(id=uuid.uuid4(), is_admin=True)
        is_db, is_runtime, is_effective = await _compute_admin_status(player, None, "TestPlayer")
        assert (is_db, is_runtime, is_effective) == (True, None, True)

    async def test_not_admin_in_either_source(self):
        player = MagicMock(id=uuid.uuid4(), is_admin=False)
        user_manager = MagicMock(is_admin=AsyncMock(return_value=False))
        is_db, is_runtime, is_effective = await _compute_admin_status(player, user_manager, "TestPlayer")
        assert (is_db, is_runtime, is_effective) == (False, False, False)

    async def test_runtime_admin_overrides_database_false(self):
        """Effective status is true if EITHER source says so (session cache can grant it)."""
        player = MagicMock(id=uuid.uuid4(), is_admin=False)
        user_manager = MagicMock(is_admin=AsyncMock(return_value=True))
        is_db, is_runtime, is_effective = await _compute_admin_status(player, user_manager, "TestPlayer")
        assert (is_db, is_runtime, is_effective) == (False, True, True)

    async def test_user_manager_lookup_error_falls_back_to_database_only(self):
        """A cache lookup failure must not crash the status command."""
        player = MagicMock(id=uuid.uuid4(), is_admin=True)
        user_manager = MagicMock(is_admin=AsyncMock(side_effect=AttributeError("cache miss")))
        is_db, is_runtime, is_effective = await _compute_admin_status(player, user_manager, "TestPlayer")
        assert (is_db, is_runtime, is_effective) == (True, None, True)

    async def test_falls_back_to_player_id_when_id_is_missing(self):
        """Some player records expose player_id instead of id (see the getattr fallback)."""
        player_id = uuid.uuid4()
        player = MagicMock(spec=["player_id", "is_admin"], player_id=player_id, is_admin=False)
        is_admin_mock: AsyncMock = AsyncMock(return_value=True)
        user_manager = MagicMock(is_admin=is_admin_mock)
        _, is_runtime, _ = await _compute_admin_status(player, user_manager, "TestPlayer")
        assert is_runtime is True
        is_admin_mock.assert_awaited_once_with(player_id)


class TestBuildAdminStatusMessage:
    """_build_admin_status_message: extracted from _handle_admin_status_command in issue #787."""

    def test_effective_admin_message_includes_privileged_guidance(self):
        # Mock's `name` constructor kwarg sets the mock's repr, not a `.name` attribute --
        # must assign it post-construction.
        player = MagicMock()
        player.name = "Armitage"
        text = _build_admin_status_message(player, True, True, True)
        assert "ADMIN STATUS FOR ARMITAGE" in text
        assert "Admin privileges: Active" in text
        assert "administrative utilities" in text

    def test_non_admin_message_includes_non_privileged_guidance(self):
        player = MagicMock()
        player.name = "Wilbur"
        text = _build_admin_status_message(player, False, None, False)
        assert "Admin privileges: Inactive" in text
        assert "- Session cache: Unavailable" in text
        assert "do not currently have administrative privileges" in text


class TestResolveAdminStatusPlayer:
    """_resolve_admin_status_player: extracted from _handle_admin_status_command in issue #787."""

    @pytest.mark.asyncio
    async def test_no_app_context_returns_error(self):
        result = await _resolve_admin_status_player(None, "TestPlayer")
        assert result == {
            "result": "Admin status information is not available.",
            "category": MessageCategory.SYSTEM_ERROR,
        }

    @pytest.mark.asyncio
    async def test_no_player_service_returns_error(self):
        request = MagicMock(app=MagicMock(state=MagicMock(spec=[])))
        result = await _resolve_admin_status_player(request, "TestPlayer")
        assert result == {
            "result": "Admin status information is not available.",
            "category": MessageCategory.SYSTEM_ERROR,
        }

    @pytest.mark.asyncio
    async def test_database_error_resolving_player_returns_error(self):
        from sqlalchemy.exc import SQLAlchemyError

        player_service = MagicMock(resolve_player_name=AsyncMock(side_effect=SQLAlchemyError("db down")))
        request = MagicMock(app=MagicMock(state=MagicMock(player_service=player_service)))
        result = await _resolve_admin_status_player(request, "TestPlayer")
        assert result == {
            "result": "Unable to resolve player 'TestPlayer': db down",
            "category": MessageCategory.SYSTEM_ERROR,
        }

    @pytest.mark.asyncio
    async def test_player_not_found_returns_error(self):
        player_service = MagicMock(resolve_player_name=AsyncMock(return_value=None))
        request = MagicMock(app=MagicMock(state=MagicMock(player_service=player_service)))
        result = await _resolve_admin_status_player(request, "TestPlayer")
        assert result == {"result": "Player 'TestPlayer' not found.", "category": MessageCategory.SYSTEM_ERROR}

    @pytest.mark.asyncio
    async def test_success_returns_player_record_and_user_manager(self):
        player = MagicMock()
        user_manager = MagicMock()
        player_service = MagicMock(resolve_player_name=AsyncMock(return_value=player))
        request = MagicMock(app=MagicMock(state=MagicMock(player_service=player_service, user_manager=user_manager)))
        result = await _resolve_admin_status_player(request, "TestPlayer")
        assert result == (player, user_manager)
