"""
Player room validation helpers for PlayerRepository.

Validates and fixes invalid player room assignments against the room cache.
"""

from collections.abc import Mapping

from structlog.stdlib import BoundLogger

from server.constants.instance_rooms import is_instance_room_id
from server.models.player_snapshot import PlayerSnapshot

FALLBACK_ROOM_ID = "earth_arkhamcity_sanitarium_room_foyer_001"


def _is_exempt(room_cache: Mapping[str, object], room_id: str | None, tutorial_instance_id: object) -> bool:
    """True if a saved room must not be judged: cache empty, an instance room, or a player in the tutorial.

    A tutorial player (tutorial_instance_id set) is placed by the reconnect path, so whatever room was
    saved for them (an instance room, a template room, or one since removed) must not relocate them here.
    """
    if not room_cache:
        return True
    if room_id and is_instance_room_id(room_id):
        return True
    return bool(tutorial_instance_id)


def orphaned_room_fallback(room_cache: Mapping[str, object], room_id: str, tutorial_instance_id: object) -> str | None:
    """Where to move a player whose saved room no longer exists, or None to leave them where they are."""
    if _is_exempt(room_cache, room_id, tutorial_instance_id) or room_id in room_cache:
        return None
    return FALLBACK_ROOM_ID if FALLBACK_ROOM_ID in room_cache else None


def should_skip_room_validation(room_cache: Mapping[str, object], player: PlayerSnapshot) -> bool:
    """Return True if room validation should be skipped (cache empty, in an instance, or in the tutorial)."""
    return _is_exempt(room_cache, player.current_room_id, getattr(player, "tutorial_instance_id", None))


def validate_and_fix_player_room(room_cache: Mapping[str, object], player: PlayerSnapshot, logger: BoundLogger) -> bool:
    """
    Validate player's current room and fix it on this copy if invalid.

    Nothing is saved here: the player registry owns the stored room and repairs it when it loads the player.

    Args:
        room_cache: Shared room cache for validation
        player: Player to validate
        logger: Logger for debug/info messages

    Returns:
        bool: True if room was fixed, False if valid
    """
    if should_skip_room_validation(room_cache, player) or player.current_room_id in room_cache:
        return False
    fallback = orphaned_room_fallback(room_cache, player.current_room_id, None)
    if fallback is None:
        logger.debug(
            "Player in invalid room and fallback room not in cache, skipping fix",
            player_id=player.player_id,
            player_name=player.name,
            invalid_room_id=player.current_room_id,
            fallback_room_id=FALLBACK_ROOM_ID,
        )
        return False
    logger.info(
        "Player in invalid room, moving to Main Foyer",
        player_id=player.player_id,
        player_name=player.name,
        invalid_room_id=player.current_room_id,
        fallback_room_id=fallback,
    )
    player.current_room_id = fallback
    return True
