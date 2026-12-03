"""Cleansing rite that pares back corruption's grip on the mind."""

from __future__ import annotations

from datetime import UTC, datetime

from ..alias_storage import AliasStorage
from ..services.corruption_service import CorruptionActionOnCooldownError, CorruptionService
from ..structured_logging.enhanced_logging_config import get_logger
from ..utils.command_parser import get_username_from_user
from .inventory_command_helpers import player_registry

logger = get_logger(__name__)

_ACTION_CODE = "cleanse"


def _format_cooldown_message(cooldown_expires_at: datetime) -> dict[str, str]:
    """Format cooldown error message with remaining time."""
    expiry = cooldown_expires_at if cooldown_expires_at.tzinfo is not None else cooldown_expires_at.replace(tzinfo=UTC)
    remaining_seconds = max(0.0, (expiry - datetime.now(UTC)).total_seconds())
    remaining_hours = remaining_seconds / 3600
    return {
        "result": (
            "The cleansing rite still lingers in your blood; another so soon would do more harm than "
            f"good. Return in {remaining_hours:.1f} hours to try again."
        )
    }


async def handle_cleanse_command(
    _command_data: dict[str, object],
    current_user: dict[str, object],
    request: object,
    _alias_storage: AliasStorage | None,
    player_name: str,
) -> dict[str, str]:
    """Undertake a cleansing rite to pare back accrued corruption."""
    _ = (request, player_name)
    username = get_username_from_user(current_user)
    registry = player_registry()
    player = await registry.get_by_name(username)
    if player is None:
        logger.error("Cleanse command failed to locate player", username=username)
        return {"result": "Your identity wavers in the void. Try again after stabilizing your presence."}

    room_id = player.row.current_room_id
    # The cooldown check, the change and the new cooldown are one registry unit (ADR-029 step 5c).
    service = CorruptionService(registry)
    try:
        result = await service.perform_recovery_action(
            player.player_id,
            action_code=_ACTION_CODE,
            location_id=str(room_id) if room_id else None,
        )
    except CorruptionActionOnCooldownError:
        expiry = await service.get_cooldown_expiry(player.player_id, _ACTION_CODE)
        if expiry:
            return _format_cooldown_message(expiry)
        return {"result": "The rite's residue has not yet faded; patience is required."}

    return {
        "result": (
            f"You complete the cleansing rite. Corruption recedes by {abs(result.delta)}, "
            f"settling at {result.new_value}/100."
        )
    }


__all__ = ["handle_cleanse_command"]
