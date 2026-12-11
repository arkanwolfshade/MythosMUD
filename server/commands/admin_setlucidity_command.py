"""
Admin command to set player lucidity levels for testing.

This module provides the handler for the admin setlucidity command,
allowing administrators to set a target player's LCD (Lucidity Countdown) value.
"""

# pylint: disable=too-many-arguments,too-many-locals,too-many-return-statements  # Reason: Admin commands require many parameters and intermediate variables for complex game logic and multiple return statements for early validation returns

from __future__ import annotations

import uuid
from dataclasses import dataclass
from typing import Any, Protocol, cast

from sqlalchemy.exc import SQLAlchemyError

from ..alias_storage import AliasStorage
from ..constants.lucidity import STARTING_LCD
from ..exceptions import DatabaseError
from ..services.lucidity_helpers import CatatoniaObserverProtocol, PlayerGoneError
from ..services.lucidity_service import LucidityService
from ..structured_logging.admin_actions_logger import get_admin_actions_logger
from ..structured_logging.enhanced_logging_config import get_logger
from .command_results import command_error
from .inventory_command_helpers import player_registry

logger = get_logger(__name__)


class PlayerLike(Protocol):  # pylint: disable=too-few-public-methods  # Reason: PEP 544 Protocol stub; fields only
    """Structural shape admin commands need from a resolved player record."""

    current_room_id: str | None


class AdminCheckerLike(Protocol):  # pylint: disable=too-few-public-methods  # Reason: PEP 544 Protocol stub
    """Structural shape admin commands need from the user manager."""

    async def is_admin(self, player_id: str) -> bool:
        """Whether the player is an administrator."""
        ...  # pylint: disable=unnecessary-ellipsis  # Reason: basedpyright requires an explicit stub body for a non-None Protocol return type


class PlayerServiceLike(Protocol):  # pylint: disable=too-few-public-methods  # Reason: PEP 544 Protocol stub
    """Structural shape admin commands need from the player service."""

    async def resolve_player_name(self, name: str) -> PlayerLike | None:
        """Resolve a player name to a player record, or None if not found."""


def _extract_command_args(command_data: dict[str, Any]) -> tuple[str | None, int | None]:
    """Extract target_player and lcd_value from command_data."""
    target_player = command_data.get("target_player") or command_data.get("target_name")
    lcd_value = command_data.get("lcd_value") or command_data.get("value")
    if lcd_value is None:
        args = command_data.get("args", [])
        if len(args) >= 2:
            target_player = args[0] if not target_player else target_player
            try:
                lcd_value = int(args[1])
            except ValueError, TypeError:
                lcd_value = None
    return target_player, lcd_value


def _validate_lcd_value(lcd_value: Any, player_name: str) -> tuple[int | None, dict[str, str] | None]:
    """Validate LCD value is integer and in valid range (-100 to 100)."""
    if lcd_value is None:
        return None, {
            "result": "Usage: admin setlucidity <target_player> <lcd_value>\nLCD value must be between -100 and 100."
        }

    try:
        lcd_value_int = int(lcd_value)
    except ValueError, TypeError:
        logger.warning("Admin setlucidity command with invalid LCD value", player_name=player_name, lcd_value=lcd_value)
        return None, command_error(
            f"Invalid LCD value '{lcd_value}'. LCD value must be an integer between -100 and 100."
        )

    if lcd_value_int < -100 or lcd_value_int > 100:
        logger.warning(
            "Admin setlucidity command with LCD value out of range", player_name=player_name, lcd_value=lcd_value_int
        )
        return None, command_error(
            f"LCD value {lcd_value_int} is out of range. LCD value must be between -100 and 100."
        )

    return lcd_value_int, None


async def check_admin_permissions(
    app: Any, player_name: str, player_service: Any
) -> tuple[Any | None, dict[str, str] | None]:
    """Check if current player is admin and return player object."""
    user_manager = getattr(app.state, "user_manager", None)
    if not user_manager:
        logger.warning("Admin setlucidity command failed - no user manager", player_name=player_name)
        return None, command_error("Admin setlucidity functionality is not available.")

    current_player_obj = await player_service.resolve_player_name(player_name)
    if not current_player_obj:
        return None, command_error("Current player not found.")

    current_user_id = str(current_player_obj.id)
    if not await cast(AdminCheckerLike, user_manager).is_admin(current_user_id):
        logger.warning("Admin setlucidity command denied - not admin", player_name=player_name)
        return None, command_error("You do not have permission to use this command.")

    return current_player_obj, None


async def get_current_lcd(target_player_id: uuid.UUID) -> int:
    """The player's LCD from the player registry (ADR-029 step 5b-i), or the starting 100 if there is no such player."""
    player = await player_registry().get(target_player_id)
    return player.lucidity.lcd if player is not None else STARTING_LCD


@dataclass
class LucidityChangeCtx:
    """Bundle for _apply_lucidity_change (lizard PARAM)."""

    lucidity_service: LucidityService
    target_player_id: uuid.UUID
    current_lcd: int
    target_lcd: int
    player_name: str
    current_user_id: str
    target_player: str


def _log_lucidity_success(ctx: LucidityChangeCtx, adjustment_result: Any) -> dict[str, str]:
    try:
        admin_logger = get_admin_actions_logger()
        admin_logger.log_admin_command(
            admin_name=ctx.player_name,
            command=f"admin setlucidity {ctx.target_player} {ctx.target_lcd}",
            success=True,
            additional_data={
                "target_player": ctx.target_player,
                "target_player_id": str(ctx.target_player_id),
                "previous_lcd": ctx.current_lcd,
                "new_lcd": adjustment_result.new_lcd,
                "previous_tier": adjustment_result.previous_tier,
                "new_tier": adjustment_result.new_tier,
            },
        )
    except (OSError, AttributeError, TypeError) as log_exc:
        logger.warning("Failed to log admin setlucidity command", player_name=ctx.player_name, error=str(log_exc))
    logger.info(
        "Admin setlucidity command successful",
        admin_name=ctx.player_name,
        target_player=ctx.target_player,
        previous_lcd=ctx.current_lcd,
        new_lcd=adjustment_result.new_lcd,
        previous_tier=adjustment_result.previous_tier,
        new_tier=adjustment_result.new_tier,
    )
    return {
        "result": (
            f"Set {ctx.target_player}'s LCD from {ctx.current_lcd} to {adjustment_result.new_lcd} "
            f"({adjustment_result.previous_tier} -> {adjustment_result.new_tier})."
        )
    }


async def _apply_lucidity_change(ctx: LucidityChangeCtx) -> dict[str, str] | None:
    """Apply lucidity adjustment and return result message or None on error."""
    target = ctx.target_lcd
    try:
        # Computed from the live LCD inside the unit, so a change since the read cannot make the result miss.
        adjustment_result = await ctx.lucidity_service.apply_lucidity_adjustment(
            player_id=ctx.target_player_id,
            delta=lambda current: target - current,
            reason_code="admin_set",
            metadata={
                "admin_name": ctx.player_name,
                "admin_id": ctx.current_user_id,
                "previous_lcd": ctx.current_lcd,
                "target_lcd": ctx.target_lcd,
                "command": "admin setlucidity",
            },
        )
        return _log_lucidity_success(ctx, adjustment_result)
    except (DatabaseError, SQLAlchemyError, PlayerGoneError, ValueError, TypeError, AttributeError) as adjust_exc:
        logger.error(
            "Admin setlucidity command failed during adjustment",
            player_name=ctx.player_name,
            target_player=ctx.target_player,
            error=str(adjust_exc),
            error_type=type(adjust_exc).__name__,
        )
        return command_error(f"Error setting lucidity for {ctx.target_player}: {str(adjust_exc)}")


def get_player_service_from_app(app: object) -> PlayerServiceLike | None:
    """Get player service from container, fallback to app.state for backward compatibility."""
    if not app:
        return None
    # app.state is Starlette's untyped `State` bag (its own `__getattr__` is declared `Any`) --
    # cast immediately at this boundary rather than let that Any propagate into our code.
    state = cast("object | None", getattr(app, "state", None))
    if state is None:
        return None
    container = cast("object | None", getattr(state, "container", None))
    if container is not None:
        return cast("PlayerServiceLike | None", getattr(container, "player_service", None))
    return cast("PlayerServiceLike | None", getattr(state, "player_service", None))


def _get_catatonia_registry_from_app(app: object) -> CatatoniaObserverProtocol | None:
    """Get catatonia registry from container, fallback to app.state for backward compatibility."""
    if not app:
        return None
    state = cast("object | None", getattr(app, "state", None))
    if state is None:
        return None
    container = cast("object | None", getattr(state, "container", None))
    if container is not None:
        return cast("CatatoniaObserverProtocol | None", getattr(container, "catatonia_registry", None))
    return cast("CatatoniaObserverProtocol | None", getattr(state, "catatonia_registry", None))


async def resolve_target_player(
    player_service: Any, target_player: str
) -> tuple[uuid.UUID | None, dict[str, str] | None]:
    """Resolve target player name to UUID, returning error message if not found."""
    target_player_obj = await player_service.resolve_player_name(target_player)
    if not target_player_obj:
        return None, command_error(f"Player '{target_player}' not found.")

    target_player_id = (
        uuid.UUID(target_player_obj.id) if isinstance(target_player_obj.id, str) else target_player_obj.id
    )
    return target_player_id, None


async def _execute_lucidity_change(  # pylint: disable=too-many-arguments,too-many-positional-arguments  # Reason: Lucidity change execution requires 6 parameters for player ID, LCD value, observer, and audit tracking (player name, current user, target player); combining into a dataclass would add unnecessary complexity for a helper function
    target_player_id: uuid.UUID,
    lcd_value_int: int,
    catatonia_observer: Any | None,
    player_name: str,
    current_user_id: str,
    target_player: str,
) -> dict[str, str] | None:
    """Set the player's lucidity through LucidityService on the player registry."""
    try:
        lucidity_service = LucidityService(player_registry(), catatonia_observer=catatonia_observer)
        current_lcd = await get_current_lcd(target_player_id)
        return await _apply_lucidity_change(
            LucidityChangeCtx(
                lucidity_service,
                target_player_id,
                current_lcd,
                lcd_value_int,
                player_name,
                current_user_id,
                target_player,
            )
        )

    except (DatabaseError, SQLAlchemyError, ValueError, TypeError, AttributeError, OSError, RuntimeError) as e:
        logger.error(
            "Admin setlucidity command error", admin_name=player_name, target_player=target_player, error=str(e)
        )
        try:
            admin_logger = get_admin_actions_logger()
            admin_logger.log_admin_command(
                admin_name=player_name,
                command=f"admin setlucidity {target_player} {lcd_value_int}",
                success=False,
                additional_data={"error": str(e), "error_type": type(e).__name__},
            )
        except OSError, AttributeError, TypeError:
            pass  # Ignore logging errors if command itself failed
        return command_error(f"Error setting lucidity for {target_player}: {str(e)}")


async def _validate_command_context(
    request: Any, command_data: dict[str, Any], player_name: str
) -> tuple[Any, str | None, int | None, dict[str, str] | None]:
    """Validate command context and extract arguments, returning error if validation fails."""
    app = request.app if request else None
    if not app:
        logger.warning("Admin setlucidity command failed - no application context", player_name=player_name)
        return None, None, None, command_error("Admin setlucidity functionality is not available.")

    target_player, lcd_value = _extract_command_args(command_data)
    if not target_player:
        logger.warning(
            "Admin setlucidity command with no target player", player_name=player_name, command_data=command_data
        )
        return app, None, None, command_error("Usage: admin setlucidity <target_player> <lcd_value>")

    lcd_value_int, validation_error = _validate_lcd_value(lcd_value, player_name)
    if validation_error or lcd_value_int is None:
        return app, target_player, None, validation_error or command_error("LCD value is required.")

    return app, target_player, lcd_value_int, None


async def _setup_command_execution(
    app: Any, player_name: str, target_player: str, player_service: Any
) -> tuple[str | None, uuid.UUID | None, dict[str, str] | None]:
    """Setup command execution by checking permissions and resolving target player."""
    current_player_obj, permission_error = await check_admin_permissions(app, player_name, player_service)
    if permission_error or current_player_obj is None:
        return None, None, permission_error or command_error("Current player not found.")

    current_user_id = str(current_player_obj.id)

    target_player_id, resolve_error = await resolve_target_player(player_service, target_player)
    if resolve_error:
        return current_user_id, None, resolve_error

    return current_user_id, target_player_id, None


async def _handle_admin_set_lucidity_command(  # pylint: disable=too-many-arguments  # Reason: Admin command requires many parameters for complex lucidity logic
    command_data: dict[str, Any],
    current_user: dict[str, Any],
    request: Any,
    alias_storage: AliasStorage | None,
    player_name: str,
) -> dict[str, str]:
    """Handle the admin setlucidity command to set a player's LCD value."""
    _ = current_user  # Intentionally unused - part of standard command handler interface
    _ = alias_storage  # Intentionally unused - part of standard command handler interface

    logger.debug("Processing admin setlucidity command", player_name=player_name, command_data=command_data)

    # Validate context and extract arguments
    app, target_player, lcd_value_int, context_error = await _validate_command_context(
        request, command_data, player_name
    )
    if context_error:
        return context_error

    # Type guards: ensure values are not None after validation
    # If context_error is None, target_player and lcd_value_int should be valid
    if target_player is None:
        return command_error("Target player is required.")
    if lcd_value_int is None:
        return command_error("LCD value is required.")

    # Get player service from container
    player_service = get_player_service_from_app(app)
    if not player_service:
        return command_error("Player service not available.")

    # Setup execution context
    current_user_id, target_player_id, setup_error = await _setup_command_execution(
        app, player_name, target_player, player_service
    )
    if setup_error or not current_user_id or not target_player_id:
        return setup_error or command_error("Failed to setup command execution.")

    # Get catatonia registry and execute change
    catatonia_observer = _get_catatonia_registry_from_app(app)
    return await _execute_lucidity_change(
        target_player_id, lcd_value_int, catatonia_observer, player_name, current_user_id, target_player
    ) or command_error("Failed to set lucidity. Please try again.")
