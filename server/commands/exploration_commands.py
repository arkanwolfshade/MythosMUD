"""
Exploration commands for MythosMUD.

This module contains handlers for exploration-related commands like look and go.
This is a thin wrapper that imports and re-exports command handlers from separate modules.
"""

from typing import Any

from ..alias_storage import AliasStorage
from .command_results import command_error

# Import go command handler
from .go_command import handle_go_command
from .inventory_command_helpers import player_registry

# Import look command handler
from .look_command import handle_look_command


async def handle_explore_command(
    command_data: dict[str, Any],
    current_user: dict[str, Any],
    _request: object,
    _alias_storage: AliasStorage | None,
    player_name: str,
) -> dict[str, str]:
    """
    Handle exploration requests by returning a simple message.

    This lightweight implementation keeps parity with existing unit tests and
    avoids side effects while broader exploration features live elsewhere.
    """
    target_name = command_data.get("name") or player_name or current_user.get("name")
    player = await player_registry().get_by_name(str(target_name))

    if player is None:
        return command_error("Player not found for exploration.")

    return {"result": f"{target_name} explores the surrounding area."}


# Re-export public functions for backward compatibility
__all__ = ["handle_look_command", "handle_go_command", "handle_explore_command"]
