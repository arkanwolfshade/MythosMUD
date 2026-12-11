"""
Admin mute command handlers for MythosMUD.

This module provides handlers for mute/unmute administrative commands.
"""

# pylint: disable=too-many-return-statements  # Reason: Command handlers require multiple return statements for early validation returns (input validation, permission checks, error handling)

# pylint: disable=too-many-locals,too-many-return-statements  # Reason: Command handlers require many intermediate variables for complex game logic and multiple return statements for early validation returns

import uuid
from collections.abc import Mapping
from typing import Any, Protocol, cast

from sqlalchemy.exc import SQLAlchemyError

from ..alias_storage import AliasStorage
from ..exceptions import DatabaseError
from ..structured_logging.enhanced_logging_config import get_logger
from .admin_setlucidity_command import check_admin_permissions
from .command_results import command_error

logger = get_logger(__name__)


class _PlayerRef(Protocol):  # pylint: disable=too-few-public-methods  # Reason: Protocol stub
    """What the add_admin flow reads from a resolved player."""

    id: uuid.UUID | str


class _PlayerResolver(Protocol):  # pylint: disable=too-few-public-methods  # Reason: Protocol stub
    """PlayerService surface used by the add_admin flow."""

    async def resolve_player_name(self, player_name: str) -> _PlayerRef | None: ...  # pylint: disable=missing-function-docstring


class _AdminGrantor(Protocol):  # pylint: disable=too-few-public-methods  # Reason: Protocol stub
    """UserManager surface used by the add_admin flow."""

    async def add_admin(self, player_id: uuid.UUID | str, player_name: str | None = None) -> bool: ...  # pylint: disable=missing-function-docstring


def _add_admin_services(request: object) -> tuple[_AdminGrantor | None, _PlayerResolver | None]:
    """UserManager and PlayerService from app.state, typed to what the add_admin flow uses."""
    app = cast(object | None, getattr(request, "app", None))
    state = cast(object | None, getattr(app, "state", None))
    return (
        cast(_AdminGrantor | None, getattr(state, "user_manager", None)),
        cast(_PlayerResolver | None, getattr(state, "player_service", None)),
    )


def _mute_command_app(request: Any) -> Any | None:
    """Return FastAPI app from request, or None when request/app is missing."""
    return request.app if request else None


def extract_mute_target(command_data: Mapping[str, object]) -> str | None:
    """Extract target player name from validated command payload."""
    target = command_data.get("target_player") or command_data.get("target_name")
    return target if isinstance(target, str) else None


def parse_mute_duration_minutes(duration_minutes: object) -> int | None:
    """Parse optional duration; None (or 0) means permanent mute."""
    return int(duration_minutes) if isinstance(duration_minutes, int | str) and duration_minutes else None


def mute_duration_display(duration: int | None) -> str:
    """Human-readable duration suffix for mute success messages."""
    return f"for {duration} minutes" if duration else "permanently"


async def _resolve_muter_and_target_players(
    player_service: Any | None,
    player_name: str,
    target_player: str,
) -> tuple[str | None, Any | None, dict[str, str] | None]:
    """Resolve muter and target; return error dict when lookup fails."""
    if not player_service:
        return None, None, command_error("Player service not available.")

    current_player_obj = await player_service.resolve_player_name(player_name)
    if not current_player_obj:
        return None, None, command_error("Current player not found.")

    target_player_obj = await player_service.resolve_player_name(target_player)
    if not target_player_obj:
        return None, None, command_error(f"Player '{target_player}' not found.")

    return str(current_player_obj.id), target_player_obj, None


def _mute_success_result(target_player: str, duration: int | None, admin_name: str) -> dict[str, str]:
    """Build success response after mute_player returns True."""
    duration_text = mute_duration_display(duration)
    logger.info(
        "Player muted successfully",
        admin_name=admin_name,
        target_player=target_player,
        duration_text=duration_text,
    )
    return {"result": f"You have muted {target_player} {duration_text}."}


async def _perform_mute(
    user_manager: Any,
    player_service: Any | None,
    player_name: str,
    target_player: str,
    duration: int | None,
) -> dict[str, str]:
    """Resolve players and invoke user_manager.mute_player."""
    muter_id, target_player_obj, resolve_error = await _resolve_muter_and_target_players(
        player_service, player_name, target_player
    )
    if resolve_error or muter_id is None or target_player_obj is None:
        return resolve_error or command_error("Player resolution failed.")

    # Reason: DYNAMIC_DISPATCH - user_manager is Any per this module's established convention
    # (app.state services aren't typed here); awaiting it only moved the existing finding's column.
    # Appropriate because: mirrors the identical suppressed unmute_player call in _perform_unmute.
    success = await user_manager.mute_player(  # pyright: ignore[reportAny]
        muter_id=muter_id,
        muter_name=player_name,
        target_id=target_player_obj.id,
        target_name=target_player,
        duration_minutes=duration,
        reason="",
    )
    if success:
        return _mute_success_result(target_player, duration, player_name)

    logger.warning("Mute command failed", admin_name=player_name, target_player=target_player)
    return command_error(f"Failed to mute {target_player}.")


async def _perform_unmute(
    # Reason: DYNAMIC_DISPATCH - app.state services (user_manager, player_service) are untyped
    # throughout this module; mirrors _perform_mute's identical, unsuppressed parameter shape.
    # Appropriate because: introducing a Protocol for these app.state services is out of scope
    # for this complexity-only extraction.
    user_manager: Any,  # pyright: ignore[reportAny, reportExplicitAny]
    # Reason: DYNAMIC_DISPATCH - app.state services are untyped throughout this module.
    # Appropriate because: mirrors _perform_mute's identical, unsuppressed parameter shape above.
    player_service: Any | None,  # pyright: ignore[reportExplicitAny]
    player_name: str,
    target_player: str,
) -> dict[str, str]:
    """Resolve players and invoke user_manager.unmute_player."""
    muter_id, target_player_obj, resolve_error = await _resolve_muter_and_target_players(
        player_service, player_name, target_player
    )
    if resolve_error or muter_id is None or target_player_obj is None:
        return resolve_error or command_error("Player resolution failed.")

    # Reason: DYNAMIC_DISPATCH - user_manager is Any per this module's own established,
    # unsuppressed convention (app.state services aren't typed here); target_player_obj.id is
    # likewise Any from the same untyped player_service.resolve_player_name() lookup.
    # Appropriate because: mirrors _perform_mute's identical, unsuppressed call shape above;
    # introducing a Protocol for these app.state services is out of scope for this extraction.
    success = await user_manager.unmute_player(  # pyright: ignore[reportAny]
        unmuter_id=muter_id,
        unmuter_name=player_name,
        # Reason: DYNAMIC_DISPATCH - target_player_obj is Any from the untyped
        # player_service.resolve_player_name() lookup above.
        # Appropriate because: same unsuppressed convention as the call above.
        target_id=target_player_obj.id,  # pyright: ignore[reportAny]
        target_name=target_player,
    )
    if success:
        logger.info("Player unmuted successfully", admin_name=player_name, target_player=target_player)
        return {"result": f"You have unmuted {target_player}."}

    # Idempotent: tests and players often run `unmute` to clear stale state when no mute row exists.
    # Reason: DYNAMIC_DISPATCH - user_manager is Any per this module's established convention.
    # Appropriate because: same unsuppressed call shape as _perform_mute above.
    if not user_manager.is_player_muted(muter_id, target_player_obj.id):  # pyright: ignore[reportAny]
        logger.debug("Unmute no-op; target was not muted", admin_name=player_name, target_player=target_player)
        return {"result": f"You have unmuted {target_player}."}

    logger.warning("Unmute command failed", admin_name=player_name, target_player=target_player)
    return command_error(f"Failed to unmute {target_player}.")


async def handle_mute_command(
    command_data: dict[str, Any],
    current_user: dict[str, Any],
    request: Any,
    alias_storage: AliasStorage | None,
    player_name: str,
) -> dict[str, str]:
    """
    Handle the mute command for muting other players.

    Args:
        command_data: Command data dictionary containing validated command information
        current_user: Current user information
        request: FastAPI request object
        alias_storage: Alias storage instance
        player_name: Player name for logging

    Returns:
        dict: Mute command result
    """
    _ = current_user  # Intentionally unused - part of standard command handler interface
    _ = alias_storage  # Intentionally unused - part of standard command handler interface
    logger.debug("Processing mute command", player_name=player_name, command_data=command_data)

    app = _mute_command_app(request)
    user_manager = app.state.user_manager if app else None
    if not user_manager:
        logger.warning("Mute command failed - no user manager", player_name=player_name)
        return command_error("Mute functionality is not available.")

    target_player = extract_mute_target(command_data)
    if not target_player:
        logger.warning("Mute command with no target player", player_name=player_name, command_data=command_data)
        return command_error("Usage: mute <player_name> [duration_in_minutes]")

    duration = parse_mute_duration_minutes(command_data.get("duration_minutes"))
    player_service = app.state.player_service if app else None

    try:
        return await _perform_mute(user_manager, player_service, player_name, target_player, duration)
    except (DatabaseError, SQLAlchemyError, ValueError, TypeError, AttributeError) as e:
        logger.error("Mute command error", admin_name=player_name, target_player=target_player, error=str(e))
        return command_error(f"Error muting {target_player}: {str(e)}")


async def handle_unmute_command(
    command_data: dict[str, Any],
    current_user: dict[str, Any],
    request: Any,
    alias_storage: AliasStorage | None,
    player_name: str,
) -> dict[str, str]:
    """
    Handle the unmute command for unmuting other players.

    Args:
        command_data: Command data dictionary containing validated command information
        current_user: Current user information
        request: FastAPI request object
        alias_storage: Alias storage instance
        player_name: Player name for logging

    Returns:
        dict: Unmute command result
    """
    _ = current_user  # Intentionally unused - part of standard command handler interface
    _ = alias_storage  # Intentionally unused - part of standard command handler interface
    logger.debug("Processing unmute command", player_name=player_name, command_data=command_data)

    app = request.app if request else None
    user_manager = app.state.user_manager if app else None

    if not user_manager:
        logger.warning("Unmute command failed - no user manager", player_name=player_name)
        return command_error("Unmute functionality is not available.")

    # Extract target player from command_data
    target_player = cast(str | None, command_data.get("target_player"))

    if not target_player:
        # If target player is not in command_data, this is a validation issue
        logger.warning("Unmute command with no target player", player_name=player_name, command_data=command_data)
        return command_error("Usage: unmute <player_name>")

    # Reason: DYNAMIC_DISPATCH - app.state services are untyped throughout this module.
    # Appropriate because: same unsuppressed convention as handle_mute_command's identical lookup.
    player_service = app.state.player_service if app else None  # pyright: ignore[reportAny]

    try:
        return await _perform_unmute(user_manager, player_service, player_name, target_player)
    except (DatabaseError, SQLAlchemyError, ValueError, TypeError, AttributeError) as e:
        logger.error("Unmute command error", admin_name=player_name, target_player=target_player, error=str(e))
        return command_error(f"Error unmuting {target_player}: {str(e)}")


async def handle_add_admin_command(
    command_data: dict[str, Any],
    current_user: dict[str, Any],
    request: Any,
    alias_storage: AliasStorage | None,
    player_name: str,
) -> dict[str, str]:
    """
    Handle the add_admin command for adding administrators.

    Args:
        command_data: Command data dictionary containing args and other info
        current_user: Current user information
        request: FastAPI request object
        alias_storage: Alias storage instance
        player_name: Player name for logging

    Returns:
        dict: Add admin command result
    """
    _ = alias_storage, current_user  # Intentionally unused - part of standard command handler interface
    # Extract args from command_data while supporting legacy and new validation payloads
    args: list[Any] = command_data.get("args", [])
    target_player = command_data.get("target_player")
    if not target_player and args:
        target_player = args[0]

    logger.debug("Processing add_admin command", player_name=player_name, args=args)

    app = request.app if request else None
    user_manager, player_service = _add_admin_services(cast(object, request))

    if not user_manager or not player_service:
        logger.warning("Add admin command failed - no user manager", player_name=player_name)
        return command_error("Admin management is not available.")

    # Only an administrator may grant administrator privileges.
    _, permission_error = await check_admin_permissions(app, player_name, player_service)
    if permission_error:
        return permission_error

    if not target_player:
        logger.warning("Add admin command with insufficient arguments", player_name=player_name, args=args)
        return command_error("Usage: add_admin <player_name>")

    try:
        target = await player_service.resolve_player_name(cast(str, target_player))
        if target is None:
            return command_error(f"Player '{target_player}' not found.")
        success = await user_manager.add_admin(target.id, cast(str, target_player))
        if success:
            logger.info("Admin added successfully", admin_name=player_name, target_player=target_player)
            return {"result": f"{target_player} has been granted administrator privileges."}

        logger.warning("Add admin command failed", admin_name=player_name, target_player=target_player)
        return command_error(f"Failed to grant administrator privileges to {target_player}.")
    except (ValueError, TypeError, AttributeError, KeyError, DatabaseError, SQLAlchemyError) as e:
        logger.error("Add admin command error", admin_name=player_name, target_player=target_player, error=str(e))
        return command_error(f"Error granting administrator privileges: {str(e)}")


def _mute_display_target(category_name: str, target_id_or_channel: Any, mute_info: dict[str, Any]) -> str:
    """Format mute target label for display based on category."""
    if category_name == "channel_mutes":
        return f"#{mute_info.get('channel', target_id_or_channel)}"
    return str(mute_info.get("target_name", target_id_or_channel))


def _format_mute_line(category_name: str, target_id_or_channel: Any, mute_info: dict[str, Any]) -> str:
    """Format a single mute entry with expiration info."""
    target_display = _mute_display_target(category_name, target_id_or_channel, mute_info)
    expires_at = mute_info.get("expires_at")
    if expires_at:
        return f"{target_display} (expires: {expires_at})"
    return f"{target_display} (permanent)"


def _collect_mute_display_lines(mutes: dict[str, Any]) -> list[str]:
    """Collect formatted mute lines from player, channel, and global categories."""
    mute_list: list[str] = []
    for category_name, category_dict in mutes.items():
        if not category_dict:
            continue
        for target_id_or_channel, mute_info in category_dict.items():
            mute_list.append(_format_mute_line(category_name, target_id_or_channel, mute_info))
    return mute_list


async def _resolve_current_player_id_for_mutes(
    player_service: Any | None,
    player_name: str,
) -> tuple[Any | None, dict[str, str] | None]:
    """Resolve current player ID; return error dict when lookup fails."""
    if not player_service:
        return None, command_error("Player service not available.")

    current_player_obj = await player_service.resolve_player_name(player_name)
    if not current_player_obj:
        return None, command_error("Current player not found.")

    return current_player_obj.id, None


def _mutes_list_result(mute_list: list[str], player_name: str) -> dict[str, str]:
    """Build mutes command response from formatted lines."""
    if mute_list:
        result = "Current mutes:\n" + "\n".join(mute_list)
        logger.debug("Mutes listed successfully", player_name=player_name, count=len(mute_list))
        return {"result": result}

    logger.debug("No mutes found", player_name=player_name)
    return {"result": "No active mutes found."}


async def _perform_mutes_list(
    user_manager: Any,
    player_service: Any | None,
    player_name: str,
) -> dict[str, str]:
    """Resolve player and format their active mutes."""
    current_player_id, resolve_error = await _resolve_current_player_id_for_mutes(player_service, player_name)
    if resolve_error or current_player_id is None:
        return resolve_error or command_error("Player resolution failed.")

    mutes = user_manager.get_player_mutes(current_player_id)
    mute_list = _collect_mute_display_lines(mutes)
    return _mutes_list_result(mute_list, player_name)


async def handle_mutes_command(
    command_data: dict[str, Any],
    _current_user: dict[str, Any],
    request: Any,
    alias_storage: AliasStorage | None,
    player_name: str,
) -> dict[str, str]:
    """
    Handle the mutes command for listing current mutes.

    Args:
        command_data: Command data dictionary containing args and other info
        current_user: Current user information
        request: FastAPI request object
        alias_storage: Alias storage instance
        player_name: Player name for logging

    Returns:
        dict: Mutes command result
    """
    _ = alias_storage  # Intentionally unused - part of standard command handler interface
    # Extract args from command_data
    _ = command_data.get("args", [])

    logger.debug("Processing mutes command", player_name=player_name)

    app = _mute_command_app(request)
    user_manager = app.state.user_manager if app else None

    if not user_manager:
        logger.warning("Mutes command failed - no user manager", player_name=player_name)
        return command_error("Mute information is not available.")

    try:
        player_service = app.state.player_service if app else None
        return await _perform_mutes_list(user_manager, player_service, player_name)
    except (ValueError, TypeError, AttributeError, KeyError) as e:
        logger.error("Mutes command error", player_name=player_name, error=str(e))
        return command_error(f"Error retrieving mute information: {str(e)}")


__all__ = [
    "handle_mute_command",
    "handle_unmute_command",
    "handle_add_admin_command",
    "handle_mutes_command",
]
