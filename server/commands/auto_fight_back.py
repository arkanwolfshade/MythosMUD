"""
``autofightback [yes|no]`` (#992): choose to fight back, rather than dodge, when attacked in melee.

With no argument it reports the current setting. The choice is stored per character (PlayerFlag.AUTO_FIGHT_BACK)
and applies from the next swing.
"""

from __future__ import annotations

from ..alias_storage import AliasStorage
from ..models.player import PlayerFlag
from ..structured_logging.enhanced_logging_config import get_logger
from ..utils.command_parser import get_username_from_user
from .command_results import command_error
from .inventory_command_helpers import player_registry

logger = get_logger(__name__)

_STATE_LINES = {
    True: "Auto fight back is on: you strike back when attacked, at the risk of losing a close exchange.",
    False: "Auto fight back is off: you dodge when attacked.",
}


async def handle_auto_fight_back_command(
    command_data: dict[str, object],
    current_user: dict[str, object],
    _request: object,
    _alias_storage: AliasStorage | None,
    player_name: str,
) -> dict[str, object]:
    """Show or set the active character's auto fight back flag."""
    registry = player_registry()
    player = await registry.get_by_name(get_username_from_user(current_user))
    if player is None:
        logger.warning("autofightback unavailable", player=player_name)
        return dict(command_error("Character not found."))

    setting = command_data.get("action")
    if setting is None:
        on = bool(player.row.player_flags & PlayerFlag.AUTO_FIGHT_BACK)
    else:
        on = setting == "yes"
        async with registry.mutate(player.row.player_id) as aggregate:  # pylint: disable=contextmanager-generator-missing-cleanup  # Reason: @asynccontextmanager always drives this generator to completion; pylint cannot see through the wrapper
            aggregate.row.set_player_flag(PlayerFlag.AUTO_FIGHT_BACK, on)
    return {"result": _STATE_LINES[on]}
