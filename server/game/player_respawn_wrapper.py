"""
Player respawn wrapper service.

This module provides wrapper methods for player respawn operations that integrate
with the PlayerRespawnService and handle multi-character scenarios.
"""

import datetime
import uuid
from typing import TYPE_CHECKING, Any, Protocol, cast

from ..constants.spawn_defaults import LIMBO_ROOM_ID
from ..exceptions import ValidationError
from ..models.player_snapshot import PlayerSnapshot
from ..structured_logging.enhanced_logging_config import get_logger
from ..utils.enhanced_error_logging import log_and_raise_enhanced

if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio import AsyncSession

    from ..async_persistence import AsyncPersistenceLayer
    from ..services.player_respawn_service import PlayerRespawnService

logger = get_logger(__name__)


def _is_eligible_for_respawn(p: PlayerSnapshot) -> bool:
    """A player is eligible for respawn if dead, or stranded in limbo."""
    if p.is_dead():
        return True
    return str(p.current_room_id or "") == LIMBO_ROOM_ID


def _select_dead_player_for_respawn(all_players: list[PlayerSnapshot], user_id: str) -> PlayerSnapshot:
    """Pick the most-recently-active eligible (dead/limbo) character for this user."""
    dead_players = [p for p in all_players if _is_eligible_for_respawn(p)]
    if not dead_players:
        player_dp = all_players[0].get_stats().get("current_dp", 0) if all_players else None
        log_and_raise_enhanced(
            ValidationError,
            "Player must be dead to respawn (DP must be -10 or below)",
            operation="respawn_player_by_user_id",
            user_id=user_id,
            player_dp=player_dp,
            details={"user_id": user_id, "player_dp": player_dp},
            user_friendly="Player must be dead to respawn",
        )
    if len(dead_players) > 1:
        # Sort by last_active descending (most recent first) and take the first
        dead_players.sort(key=lambda p: p.last_active if p.last_active else datetime.datetime.min, reverse=True)
    return dead_players[0]


def _resolve_respawn_room_data(
    persistence: "AsyncPersistenceLayer",
    respawn_room_id: str,
    # Reason: SERIALIZATION_BOUNDARY - mirrors Room.to_dict()'s own established, unsuppressed
    # dict[str, Any] return type; a placeholder dict is returned on the not-found branch too.
    # Appropriate because: this is the same ad hoc response-shape convention as Room.to_dict()
    # and the other command-result dicts in this module; a TypedDict is out of scope here.
) -> dict[str, Any]:  # pyright: ignore[reportExplicitAny]
    """Look up the respawn room, falling back to a placeholder if it's missing."""
    room = persistence.get_room_by_id(respawn_room_id)
    if not room:
        logger.warning("Respawn room not found", respawn_room_id=respawn_room_id)
        return {"id": respawn_room_id, "name": "Unknown Room"}
    return room.to_dict()


class _ActivePlayersReader(Protocol):  # pylint: disable=too-few-public-methods  # Reason: one-method read seam
    """The one persistence read the wrapper makes (AsyncPersistenceLayer)."""

    async def get_active_players_by_user_id(self, user_id: str) -> list[PlayerSnapshot]:
        """The user's non-deleted characters."""
        ...  # pylint: disable=unnecessary-ellipsis  # Reason: basedpyright requires an explicit stub body for a non-None Protocol return type


class PlayerRespawnWrapper:
    """Wrapper service for player respawn operations."""

    def __init__(self, persistence: Any) -> None:
        """Initialize with a persistence layer."""
        self.persistence = persistence

    async def _load_active_players(self, user_id: str) -> list[PlayerSnapshot]:
        """Load all non-deleted characters for a user (multi-character support), through persistence."""
        all_players = await cast(_ActivePlayersReader, self.persistence).get_active_players_by_user_id(user_id)
        if not all_players:
            log_and_raise_enhanced(
                ValidationError,
                "Player not found for respawn",
                operation="respawn_player_by_user_id",
                user_id=user_id,
                details={"user_id": user_id},
                user_friendly="Player not found",
            )
        return all_players

    async def respawn_player_by_user_id(
        self,
        user_id: str,
        _session: "AsyncSession",
        respawn_service: "PlayerRespawnService",
        persistence: Any,  # AsyncPersistenceLayer
    ) -> dict[str, Any]:
        """
        Respawn a dead player by user ID.

        This method handles the complete respawn flow:
        1. Gets player by user_id
        2. Verifies player is dead
        3. Calls respawn service to respawn player
        4. Gets respawn room data
        5. Returns structured response

        Args:
            user_id: The user ID to respawn
            _session: Unused; the players are read through persistence (kept so callers do not change)
            respawn_service: PlayerRespawnService instance
            persistence: AsyncPersistenceLayer for room data access

        Returns:
            dict: Respawn response with player and room data

        Raises:
            ValidationError: If player not found or not dead
        """
        all_players = await self._load_active_players(user_id)
        player = _select_dead_player_for_respawn(all_players, user_id)

        player_id_uuid = uuid.UUID(str(player.player_id))
        success = await respawn_service.respawn_player(player_id_uuid)
        if not success:
            logger.error("Respawn failed", player_id=player.player_id)
            log_and_raise_enhanced(
                ValidationError,
                "Failed to respawn player",
                operation="respawn_player_by_user_id",
                user_id=user_id,
                player_id=str(player.player_id),
                details={"user_id": user_id, "player_id": str(player.player_id)},
                user_friendly="Respawn failed",
            )

        respawned = await respawn_service.player_view(player_id_uuid)  # the respawn wrote the registry, not ``player``
        respawn_room_id = respawned.row.current_room_id if respawned is not None else player.current_room_id
        # Reason: SERIALIZATION_BOUNDARY - persistence is Any per this class's own established,
        # unsuppressed __init__(persistence: Any) convention.
        # Appropriate because: consistent with the rest of this class; narrowing the constructor
        # parameter is out of scope for this complexity-only extraction.
        room_data = _resolve_respawn_room_data(persistence, respawn_room_id)  # pyright: ignore[reportAny]
        updated_stats = respawned.row.stats if respawned is not None else player.get_stats()

        logger.info("Player respawned successfully", player_id=player.player_id, respawn_room=respawn_room_id)

        return {
            "success": True,
            "player": {
                "id": player.player_id,
                "name": player.name,
                "dp": updated_stats.get("current_dp", 100),
                "max_dp": updated_stats.get("max_dp", 100),
                "current_room_id": respawn_room_id,
            },
            "room": room_data,
            "message": "You have been resurrected and returned to the waking world",
        }

    async def _load_player_for_delirium_respawn(
        self, user_id: str, respawn_service: "PlayerRespawnService"
    ) -> PlayerSnapshot:
        """Pick the user's delirious character (lucidity <= -10); an account can have several characters.

        Lucidity is read from the player registry, through the respawn service (ADR-029 step 5b-i).
        """
        players = await self._load_active_players(user_id)
        delirious: list[PlayerSnapshot] = []
        for candidate in players:
            lcd = await respawn_service.current_lcd(uuid.UUID(str(candidate.player_id)))
            if lcd is not None and lcd <= -10:
                delirious.append(candidate)
        if not delirious:
            log_and_raise_enhanced(
                ValidationError,
                "Player must be delirious to respawn (lucidity must be -10 or below)",
                operation="respawn_player_from_delirium_by_user_id",
                user_id=user_id,
                details={"user_id": user_id, "characters": len(players)},
                user_friendly="Player must be delirious to respawn",
            )
        # The one that just fell is the one the player is looking at: the most recently active.
        # last_active is a NOT NULL column, so a player that was read has one.
        return max(delirious, key=lambda candidate: cast(datetime.datetime, candidate.last_active))

    async def respawn_player_from_delirium_by_user_id(
        self,
        user_id: str,
        _session: "AsyncSession",
        respawn_service: "PlayerRespawnService",
        persistence: Any,  # AsyncPersistenceLayer
    ) -> dict[str, Any]:
        """
        Respawn a delirious player by user ID.

        This method handles the complete delirium respawn flow:
        1. Gets player by user_id
        2. Verifies player is delirious (lucidity <= -10)
        3. Calls respawn service to respawn player from delirium
        4. Gets respawn room data
        5. Returns structured response

        Args:
            user_id: The user ID to respawn
            _session: Unused; the players are read through persistence (kept so callers do not change)
            respawn_service: PlayerRespawnService instance
            persistence: AsyncPersistenceLayer for room data access

        Returns:
            dict: Respawn response with player and room data

        Raises:
            ValidationError: If player not found or not delirious
        """
        player = await self._load_player_for_delirium_respawn(user_id, respawn_service)

        player_id_uuid = uuid.UUID(str(player.player_id))
        success = await respawn_service.respawn_player_from_delirium(player_id_uuid)
        if not success:
            logger.error("Delirium respawn failed", player_id=player.player_id)
            log_and_raise_enhanced(
                ValidationError,
                "Failed to respawn player from delirium",
                operation="respawn_player_from_delirium_by_user_id",
                user_id=user_id,
                player_id=str(player.player_id),
                details={"user_id": user_id, "player_id": str(player.player_id)},
                user_friendly="Delirium respawn failed",
            )

        respawned = await respawn_service.player_view(player_id_uuid)  # the respawn wrote the registry, not ``player``
        respawn_room_id = respawned.row.current_room_id if respawned is not None else player.current_room_id
        # Reason: SERIALIZATION_BOUNDARY - persistence is Any per this class's own established,
        # unsuppressed __init__(persistence: Any) convention.
        # Appropriate because: consistent with the rest of this class; narrowing the constructor
        # parameter is out of scope for this complexity-only extraction.
        room_data = _resolve_respawn_room_data(persistence, respawn_room_id)  # pyright: ignore[reportAny]
        updated_stats = respawned.row.stats if respawned is not None else player.get_stats()

        updated_lucidity = await respawn_service.current_lcd(player_id_uuid)

        logger.info(
            "Player respawned from delirium successfully",
            player_id=player.player_id,
            respawn_room=respawn_room_id,
            new_lucidity=updated_lucidity,
        )

        return {
            "success": True,
            "player": {
                "id": player.player_id,
                "name": player.name,
                "dp": updated_stats.get("current_dp", 100),
                "max_dp": updated_stats.get("max_dp", 100),
                "lucidity": updated_lucidity,
                "current_room_id": respawn_room_id,
            },
            "room": room_data,
            "message": "You have been restored to lucidity and returned to the Sanitarium",
        }
