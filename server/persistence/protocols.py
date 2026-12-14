"""
Repository protocols for MythosMUD persistence layer.

Explicit typing.Protocol definitions for key repositories (ADR-005).
Enables dependency inversion: facade and container can depend on protocols
instead of concrete classes for better testability.
"""

# pylint: disable=unnecessary-ellipsis  # Reason: Protocol method bodies use ... per typing.Protocol convention

from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from server.models.player_data import PlayerData
    from server.models.player_snapshot import PlayerSnapshot
    from server.models.room import Room


class PlayerRepositoryProtocol(Protocol):
    """
    Protocol for player persistence operations.

    Defines the contract used by AsyncPersistenceLayer and services.
    Implemented by server.persistence.repositories.player_repository.PlayerRepository.
    """

    async def get_player_by_id(self, player_id: uuid.UUID) -> PlayerSnapshot | None:
        """Get a player by ID."""
        ...

    async def get_player_by_user_id(self, user_id: str) -> PlayerSnapshot | None:
        """Get the first active player for a user ID."""
        ...

    async def get_players_by_user_id(self, user_id: str) -> list[PlayerSnapshot]:
        """Get all players (including deleted) for a user ID."""
        ...

    async def get_active_players_by_user_id(self, user_id: str) -> list[PlayerSnapshot]:
        """Get active (non-deleted) players for a user ID."""
        ...

    async def get_player_by_name(self, name: str) -> PlayerSnapshot | None:
        """Get an active player by name (case-insensitive)."""
        ...

    async def save_player(self, player: PlayerData) -> None:
        """Save a player to the database."""
        ...

    async def list_players(self) -> list[PlayerSnapshot]:
        """List all players."""
        ...

    async def get_players_not_clearly_alive(self) -> list[PlayerSnapshot]:
        """Players whose DP is not clearly above zero (the death tick's candidates)."""
        ...

    async def get_players_in_room(self, room_id: str) -> list[PlayerSnapshot]:
        """Get all players in a specific room."""
        ...

    async def get_players_batch(self, player_ids: list[uuid.UUID]) -> list[PlayerSnapshot]:
        """Get multiple players by IDs in a single query."""
        ...

    async def soft_delete_player(self, player_id: uuid.UUID) -> bool:
        """Soft delete a player (sets is_deleted=True)."""
        ...

    async def delete_player(self, player_id: uuid.UUID) -> bool:
        """Delete a player from the database."""
        ...

    def validate_and_fix_player_room(self, player: PlayerSnapshot) -> bool:
        """Validate player's current room and fix if invalid."""
        ...


class RoomRepositoryProtocol(Protocol):
    """
    Protocol for room persistence operations.

    Defines the contract used by AsyncPersistenceLayer and services.
    Implemented by server.persistence.repositories.room_repository.RoomRepository.
    """

    def get_room_by_id(self, room_id: str) -> Room | None:
        """Get a room by ID from cache."""
        ...

    def list_rooms(self) -> list[Room]:
        """List all cached rooms."""
        ...


class CurrentLcdReader(Protocol):  # pylint: disable=too-few-public-methods  # Reason: Protocol stub
    """Reads a player's lucidity from player_lucidity (AsyncPersistenceLayer.get_current_lcd; ADR-029 step 3a)."""

    async def get_current_lcd(self, player_id: uuid.UUID) -> int:
        """The player's current LCD, or the starting value if they have no record yet."""
        ...  # pylint: disable=unnecessary-ellipsis  # Reason: basedpyright requires an explicit stub body for a non-None Protocol return type
