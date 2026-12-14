"""
Game state provision for connection management.

This module provides comprehensive game state generation for newly connected
players, including player data, room information, and occupant lists.

AI Agent: Extracted from ConnectionManager to follow Single Responsibility Principle.
Game state generation is now a focused, independently testable component.
"""
# pylint: disable=too-many-lines  # Module consolidates game-state for connections; refactor when adding more

import json
import uuid
from collections.abc import Callable
from typing import TYPE_CHECKING, Any, Protocol, cast

from ...constants.npc_disposition import NpcOccupant
from ...models.player_snapshot import PlayerSnapshot
from ...services.exit_hallucination import get_hallucinated_exits
from ...services.lucidity_tier_cache import lucidity_tier_cache
from ...services.npc_instance_service import get_npc_instance_service
from ...services.phantom_visibility import get_viewer_phantom_occupants
from ...structured_logging.enhanced_logging_config import get_logger
from ..connection_utils import get_npc_disposition_from_instance, npc_disposition_from_row, npc_occupant
from ..disconnect_grace_period import is_player_in_grace_period
from ..envelope import build_event
from ..login_grace_period import (
    get_login_grace_period_remaining,
    is_player_in_login_grace_period,
)

if TYPE_CHECKING:
    from collections.abc import Awaitable

    from ..room_subscription_manager import RoomSubscriptionManager

logger = get_logger(__name__)


class _PlayerServiceLike(Protocol):
    """Minimal duck-type for the app's PlayerService (issue #787: avoid Any at the boundary).

    The concrete PlayerService is resolved dynamically (container or app.state), so this
    names only the one method _build_client_player_data actually calls.
    """

    async def convert_player_to_schema(self, player: object) -> object:
        """Convert a Player model to its client-facing schema representation."""


class _AsyncPersistenceLike(Protocol):
    """Minimal duck-type for the async persistence layer's player lookup."""

    async def get_player_by_id(self, player_id: uuid.UUID) -> object:
        """Look up a player by UUID, returning None if not found."""


def _call_dynamic_method(obj: object, method_name: str, **kwargs: object) -> dict[str, object]:
    """Call a dict-returning method by name on an object-typed (duck-typed) value.

    getattr is required (not direct attribute access): the caller only knows the method
    exists via hasattr, not via any static type, and method_name is itself a variable.
    """
    return cast("dict[str, object]", getattr(obj, method_name)(**kwargs))


class GameStateProvider:
    """
    Provides initial game state for newly connected players.

    This class provides:
    - Player data retrieval and batch loading
    - Room data retrieval
    - NPC name resolution
    - UUID to display name conversion
    - Initial game_state event generation

    AI Agent: Single Responsibility - Game state generation only.
    """

    def __init__(
        self,
        room_manager: "RoomSubscriptionManager",
        get_async_persistence: Callable[[], Any],
        send_personal_message_callback: Callable[[uuid.UUID, dict[str, Any]], "Awaitable[dict[str, Any]]"],
        get_app: Callable[[], Any],
    ) -> None:
        """
        Initialize the game state provider.

        Args:
            room_manager: RoomSubscriptionManager instance
            get_async_persistence: Callback to get async persistence layer
            send_personal_message_callback: Callback to send personal message
            get_app: Callback to get FastAPI app instance
        """
        self.room_manager = room_manager
        self.get_async_persistence = get_async_persistence
        self.send_personal_message = send_personal_message_callback
        self.get_app = get_app

    async def get_player(self, player_id: uuid.UUID) -> PlayerSnapshot | None:
        """
        Get a player from the persistence layer (async version).

        Args:
            player_id: The player's ID (UUID)

        Returns:
            Optional[Player]: The player object or None if not found
        """
        async_persistence = self.get_async_persistence()
        player = await async_persistence.get_player_by_id(player_id)
        return cast("PlayerSnapshot | None", player)

    async def get_players_batch(self, player_ids: list[uuid.UUID]) -> dict[uuid.UUID, PlayerSnapshot]:
        """
        Get multiple players from the persistence layer in a single batch operation.

        This method optimizes room occupant lookups by using a single database query
        with IN clause instead of N individual queries, eliminating N+1 query pattern.

        Args:
            player_ids: List of player IDs to retrieve (UUIDs)

        Returns:
            dict: Mapping of player_id to Player object (only includes found players)
        """
        async_persistence = self.get_async_persistence()
        if async_persistence is None:
            logger.warning("Persistence layer not initialized for batch player lookup", player_count=len(player_ids))
            return {}

        if not player_ids:
            return {}

        # Use async_persistence batch method which uses single query with IN clause
        try:
            players = await async_persistence.get_players_batch(player_ids)
            logger.debug(
                "Batch loaded players",
                requested_count=len(player_ids),
                loaded_count=len(players),
            )
            return cast("dict[uuid.UUID, PlayerSnapshot]", players)
        except Exception as e:  # pylint: disable=broad-exception-caught  # noqa: B904  # Reason: Player batch loading errors unpredictable, must continue processing
            logger.debug("Error loading players in batch", player_count=len(player_ids), error=str(e))
            return {}

    def get_npcs_batch(self, npc_ids: list[str]) -> dict[str, str]:
        """
        Get NPC names for multiple NPCs in a batch operation.

        Args:
            npc_ids: List of NPC IDs to retrieve names for

        Returns:
            dict: Mapping of npc_id to npc_name (only includes found NPCs)

        AI: Batch loading eliminates N+1 queries when getting NPC names for room occupants.
        """
        npc_names: dict[str, str] = {}
        if not npc_ids:
            return npc_names

        try:  # pylint: disable=too-many-nested-blocks  # Reason: NPC name resolution requires complex nested logic for service lookup, lifecycle validation, and batch processing
            # Get NPC instance service for batch lookup
            npc_instance_service = get_npc_instance_service()
            if hasattr(npc_instance_service, "lifecycle_manager"):
                lifecycle_manager = npc_instance_service.lifecycle_manager
                if lifecycle_manager:
                    for npc_id in npc_ids:
                        if npc_id in lifecycle_manager.active_npcs:
                            npc_instance = lifecycle_manager.active_npcs[npc_id]
                            name = getattr(npc_instance, "name", None)
                            if name:
                                npc_names[npc_id] = name
                            else:
                                # Fallback: Extract NPC name from the NPC ID
                                npc_names[npc_id] = npc_id.split("_")[0].replace("_", " ").title()
                        else:
                            # Fallback: Extract NPC name from the NPC ID
                            npc_names[npc_id] = npc_id.split("_")[0].replace("_", " ").title()
        except Exception as e:  # pylint: disable=broad-exception-caught  # noqa: B904  # Reason: NPC name batch loading errors unpredictable, must use fallback names
            logger.debug("Error batch loading NPC names", npc_count=len(npc_ids), error=str(e))
            # Fallback: Generate names from IDs
            for npc_id in npc_ids:
                npc_names[npc_id] = npc_id.split("_")[0].replace("_", " ").title()

        logger.debug(
            "Batch loaded NPC names",
            requested_count=len(npc_ids),
            loaded_count=len(npc_names),
        )
        return npc_names

    @staticmethod
    def _resolve_user_fallback_name(player_obj: object) -> str | None:
        """Get the related User's username/display_name, tolerating missing/broken user attrs."""
        try:
            user: object = getattr(player_obj, "user", None)
            if user:
                fallback_name = getattr(user, "username", None) or getattr(user, "display_name", None)
                return fallback_name if isinstance(fallback_name, str) else None
        except Exception as e:  # pylint: disable=broad-exception-caught  # noqa: B904  # Reason: User attribute access errors unpredictable, graceful fallback if user attributes are unavailable, must continue processing
            # nosec B110 - Intentional silent handling: User attribute access errors are unpredictable,
            # and we must gracefully fallback if user attributes are unavailable
            logger.debug("Failed to access user attributes, using fallback", exc_info=e)
        return None

    @staticmethod
    def _resolve_raw_player_name(player_obj: object) -> str | None:
        """Get player_obj.name, falling back to its related User's username/display_name."""
        player_name = getattr(player_obj, "name", None)
        if player_name and isinstance(player_name, str) and player_name.strip():
            return player_name
        if not hasattr(player_obj, "user"):
            return None
        return GameStateProvider._resolve_user_fallback_name(player_obj)

    @staticmethod
    def _looks_like_uuid(candidate: str) -> bool:
        """True if candidate has UUID shape (36 chars, 4 hyphens, hex digits) -- never a display name."""
        return (
            len(candidate) == 36
            and candidate.count("-") == 4
            and all(c in "0123456789abcdefABCDEF-" for c in candidate)
        )

    def _apply_grace_period_suffixes(self, player_id_uuid: uuid.UUID, player_name: str) -> str:
        """Add "(linkdead)"/"(warded)" suffixes for disconnect/login grace periods, if checkable."""
        try:
            app = cast(object, self.get_app())
            app_state: object = getattr(app, "state", None) if app else None
            connection_manager: object = getattr(app_state, "connection_manager", None) if app_state else None
            if connection_manager:
                if is_player_in_grace_period(player_id_uuid, connection_manager):
                    player_name = f"{player_name} (linkdead)"
                # Check login grace period (can have both indicators)
                if is_player_in_login_grace_period(player_id_uuid, connection_manager):
                    player_name = f"{player_name} (warded)"
        except AttributeError, ImportError, TypeError, ValueError:
            # If we can't check grace period, use name as-is
            pass
        return player_name

    def _get_player_name_with_grace_periods(self, player_id_uuid: uuid.UUID, player_obj: object) -> str | None:
        """Get player name and add grace period indicators if applicable."""
        player_name = self._resolve_raw_player_name(player_obj)
        if not player_name or self._looks_like_uuid(player_name):
            return None
        return self._apply_grace_period_suffixes(player_id_uuid, player_name)

    async def _convert_player_uuids_to_names(self, room_data: dict[str, Any]) -> None:
        """Convert player UUIDs to names in room_data."""
        if "players" not in room_data or not isinstance(room_data["players"], list):
            return

        player_uuids = room_data["players"]
        player_names: list[str] = []
        for player_id_str in player_uuids:
            try:
                player_id_uuid = uuid.UUID(player_id_str) if isinstance(player_id_str, str) else player_id_str
                player_obj = await self.get_player(player_id_uuid)
                if player_obj:
                    player_name = self._get_player_name_with_grace_periods(player_id_uuid, player_obj)
                    if player_name:
                        player_names.append(player_name)
            except ValueError, AttributeError:
                # Skip invalid UUIDs
                pass
        room_data["players"] = player_names

    async def convert_room_uuids_to_names(self, room_data: dict[str, Any]) -> dict[str, Any]:
        """
        Convert player UUIDs and NPC IDs in room_data to names.

        CRITICAL: NEVER send UUIDs or NPC IDs to the client - this is a security issue.
        room.to_dict() returns UUIDs in "players" field and NPC IDs in "npcs" field,
        we must convert both to names.

        Args:
            room_data: Room data dictionary from room.to_dict()

        Returns:
            Modified room_data with players and NPCs as names instead of UUIDs/IDs
        """
        await self._convert_player_uuids_to_names(room_data)

        # CRITICAL FIX: Convert NPC IDs to names in room_data
        # room.to_dict() returns NPC IDs in "npcs" field, we must convert to names
        # As documented in "Resurrection and NPC Display Synchronization" - Dr. Armitage, 1930
        # NPC IDs must be resolved to display names before sending to client
        if "npcs" in room_data and isinstance(room_data["npcs"], list):
            npc_ids = cast(list[str], room_data["npcs"])
            # Batch load NPC names for efficiency
            npc_names_dict = self.get_npcs_batch(npc_ids)
            npc_occupants: list[NpcOccupant] = []
            for npc_id in npc_ids:
                if display_name := self._npc_display_name(npc_id, npc_names_dict.get(npc_id)):
                    npc_occupants.append(npc_occupant(display_name, get_npc_disposition_from_instance(npc_id)))
            # Replace NPC IDs with name + disposition entries
            room_data["npcs"] = npc_occupants

        return room_data

    @staticmethod
    def _npc_display_name(npc_id: str, npc_name: str | None) -> str | None:
        """The name to show for an NPC, or None when no usable name resolved."""
        if not (npc_name and npc_name.strip()):
            return None
        # Validate name is not an ID (check if it looks like an ID with underscores)
        # NPC IDs typically have format like "npc_type_location_timestamp_instance"
        # If the "name" is the same as the ID, skip it
        if npc_name != npc_id:
            return npc_name
        # Fallback: Generate name from ID if name resolution failed
        # This should rarely happen, but provides a safety net
        fallback_name = npc_id.split("_")[0].replace("_", " ").title()
        return fallback_name if fallback_name and fallback_name != npc_id else None

    async def get_room_occupants(
        self, room_id: str, online_players: dict[uuid.UUID, dict[str, Any]]
    ) -> list[dict[str, Any]]:
        """
        Get list of occupants in a room.

        Args:
            room_id: The room ID
            online_players: Online players dictionary

        Returns:
            List[Dict[str, Any]]: List of occupant information
        """
        online_players_str = {str(k): v for k, v in online_players.items()}
        return await self.room_manager.get_room_occupants(room_id, online_players_str)

    async def _get_room_data_with_conversion(self, room_id: str) -> dict[str, Any] | None:
        """Get room data and convert player UUIDs to names."""
        async_persistence = self.get_async_persistence()
        if not async_persistence or not room_id:
            return None

        room = async_persistence.get_room_by_id(room_id)  # Sync method, uses cache
        if not room:
            return None

        room_data = room.to_dict()
        room_data = await self.convert_room_uuids_to_names(room_data)
        return room_data

    def _add_grace_period_indicators(
        self, occupant_name: str, occ_player_id: str | uuid.UUID, connection_manager: Any
    ) -> str:
        """Add grace period indicators to occupant name."""
        try:
            occ_player_id_uuid = uuid.UUID(occ_player_id) if isinstance(occ_player_id, str) else occ_player_id
            if is_player_in_grace_period(occ_player_id_uuid, connection_manager):
                occupant_name = f"{occupant_name} (linkdead)"
            if is_player_in_login_grace_period(occ_player_id_uuid, connection_manager):
                occupant_name = f"{occupant_name} (warded)"
        except AttributeError, ImportError, TypeError, ValueError:
            pass
        return occupant_name

    async def _process_occupants_with_grace_periods(
        self,
        room_id: str,
        # Reason: SERIALIZATION_BOUNDARY - matches RoomSubscriptionManager.get_room_occupants'
        # own online_players: dict[str, Any] parameter it's passed through to below.
        # Appropriate because: per-player connection state is heterogeneous (room id, websocket
        # refs, timestamps); this parameter only removed player_id, it didn't touch this type.
        online_players: dict[uuid.UUID, dict[str, Any]],  # pyright: ignore[reportExplicitAny]
    ) -> tuple[list[str], list[str], list[NpcOccupant]]:
        """Process room occupants and separate into players and NPCs with grace period indicators."""
        occupants: list[str] = []
        player_names_list: list[str] = []
        npc_list: list[NpcOccupant] = []

        if not room_id:
            return occupants, player_names_list, npc_list

        online_players_str = {str(k): v for k, v in online_players.items()}
        occ_infos = await self.room_manager.get_room_occupants(room_id, online_players_str)

        app = self.get_app()
        connection_manager = getattr(app.state, "connection_manager", None) if app else None

        for occ_info in occ_infos:
            occupant_name: str = occ_info.get("player_name", "Unknown")
            is_npc = occ_info.get("is_npc", False)

            if is_npc:
                npc_list.append(npc_occupant(occupant_name, npc_disposition_from_row(occ_info)))
            else:
                occ_player_id = occ_info.get("player_id")
                if occ_player_id and connection_manager:
                    occupant_name = self._add_grace_period_indicators(occupant_name, occ_player_id, connection_manager)
                player_names_list.append(occupant_name)

            occupants.append(occupant_name)

        return occupants, player_names_list, npc_list

    def _get_fallback_player_data(
        self, player: PlayerSnapshot, player_id: uuid.UUID, room_id: str
    ) -> dict[str, object]:
        """Get fallback player data when PlayerService is unavailable."""
        stats_data = {}
        if hasattr(player, "get_stats"):
            stats_data = player.get_stats()
        else:
            raw_stats = getattr(player, "stats", {})
            if isinstance(raw_stats, str):
                try:
                    stats_data = json.loads(raw_stats)
                except ValueError, TypeError, json.JSONDecodeError:
                    stats_data = {}
            elif isinstance(raw_stats, dict):
                stats_data = raw_stats

        return {
            "player_id": str(getattr(player, "player_id", player_id)),
            "name": getattr(player, "name", "Unknown Player"),
            "level": getattr(player, "level", 1),
            "xp": getattr(player, "experience_points", 0),
            "current_room_id": room_id,
            "stats": stats_data,
        }

    def _resolve_player_service(self) -> "_PlayerServiceLike | None":
        """Get the app's PlayerService, preferring the container over app.state (back-compat)."""
        app = cast(object, self.get_app())
        app_state: object = getattr(app, "state", None) if app else None
        container: object = getattr(app_state, "container", None) if app_state else None
        if container:
            return cast("_PlayerServiceLike | None", getattr(container, "player_service", None))
        if app_state:
            return cast("_PlayerServiceLike | None", getattr(app_state, "player_service", None))
        return None

    async def _build_client_player_data(
        self, player_service: "_PlayerServiceLike", player: PlayerSnapshot, player_id: uuid.UUID
    ) -> dict[str, object]:
        """Convert a player to client-facing schema data via PlayerService (server-authoritative)."""
        # Server authority: fetch player from persistence for authoritative stats (current_dp, etc.)
        # The passed-in player may be a connection-cached copy with stale stats
        async_persistence = cast(object, self.get_async_persistence())
        fresh_player = (
            await cast("_AsyncPersistenceLike", async_persistence).get_player_by_id(player_id)
            if async_persistence
            else None
        )
        player_to_convert = fresh_player if fresh_player else player
        complete_player_data: object = await player_service.convert_player_to_schema(player_to_convert)
        logger.debug(
            "GameStateProvider: Retrieved complete player data with profession",
            player_id=player_id,
            has_profession=bool(getattr(complete_player_data, "profession_name", None)),
            has_stats=bool(getattr(complete_player_data, "stats", None)),
        )

        # Duck-typed: convert_player_to_schema returns a Pydantic model (v2: model_dump, v1: dict);
        # tests may also pass a plain mock, so this stays dynamic rather than importing PlayerRead.
        # getattr (not direct access) is deliberate: complete_player_data is object-typed to
        # avoid Any, and object has neither attribute statically.
        if hasattr(complete_player_data, "model_dump"):
            player_data_for_client = _call_dynamic_method(complete_player_data, "model_dump", mode="json")
        else:
            player_data_for_client = _call_dynamic_method(complete_player_data, "dict")
        if "experience_points" in player_data_for_client:
            player_data_for_client["xp"] = player_data_for_client["experience_points"]
        return player_data_for_client

    async def _get_player_data_for_client(
        self, player: PlayerSnapshot, player_id: uuid.UUID, room_id: str
    ) -> dict[str, object]:
        """Get complete player data using PlayerService or fallback."""
        try:
            player_service = self._resolve_player_service()
            if player_service:
                return await self._build_client_player_data(player_service, player, player_id)
            logger.warning(
                "PlayerService not available in game_state_provider, using basic player data",
                player_id=player_id,
            )
            return self._get_fallback_player_data(player, player_id, room_id)
        except Exception as e:  # pylint: disable=broad-exception-caught  # noqa: B904  # Reason: Player data retrieval errors unpredictable, must return fallback data
            logger.error(
                "Error getting complete player data in game_state_provider",
                error=str(e),
                player_id=player_id,
                exc_info=True,
            )
            return self._get_fallback_player_data(player, player_id, room_id)

    async def _get_following_for_client(self, player_id: uuid.UUID) -> dict[str, Any] | None:
        """Get who this player is following for client title panel: { target_name, target_type } or None."""
        try:
            app = self.get_app()
            container = getattr(getattr(app, "state", None), "container", None) if app else None
            follow_service = getattr(container, "follow_service", None) if container else None
            if not follow_service:
                return None
            following = follow_service.get_following(player_id)
            if not following:
                return None
            target_id, target_type = following
            async_persistence = self.get_async_persistence()
            if target_type == "player":
                target_player = await async_persistence.get_player_by_id(uuid.UUID(target_id))
                target_name = getattr(target_player, "name", target_id) if target_player else target_id
            else:
                # NPC: use stored display name from follow (e.g. "Sanitarium patient"), not internal id.
                target_name = follow_service.get_following_display_name(player_id) or target_id
            return {"target_name": str(target_name), "target_type": target_type}
        except (AttributeError, ImportError, TypeError, ValueError) as e:
            logger.debug(
                "Could not get following for game state",
                player_id=player_id,
                error=str(e),
            )
        return None

    def _get_login_grace_period_status(self, player_id: uuid.UUID) -> tuple[bool, float]:
        """Get login grace period status for player."""
        try:
            app = self.get_app()
            connection_manager = getattr(app.state, "connection_manager", None) if app else None
            if connection_manager and is_player_in_login_grace_period(player_id, connection_manager):
                return True, get_login_grace_period_remaining(player_id, connection_manager)
        except (AttributeError, ImportError, TypeError, ValueError) as e:
            logger.debug("Could not check login grace period for game state", player_id=player_id, error=str(e))
        return False, 0.0

    async def _get_quest_log_for_client(self, player_id: uuid.UUID) -> list[dict[str, Any]]:
        """
        Get quest log entries for the player (same shape as GET /api/players/{id}/quests).

        Returns empty list if QuestService is unavailable.
        """
        try:
            app = self.get_app()
            container = getattr(getattr(app, "state", None), "container", None) if app else None
            quest_service = getattr(container, "quest_service", None) if container else None
            if quest_service and hasattr(quest_service, "get_quest_log"):
                result = await quest_service.get_quest_log(player_id, include_completed=True)
                return cast(list[dict[str, Any]], result)
        except (AttributeError, ImportError, TypeError, ValueError) as e:
            logger.debug(
                "Could not get quest log for game state",
                player_id=player_id,
                error=str(e),
            )
        return []

    async def _get_lucidity_for_client(self, player_id: uuid.UUID) -> tuple[str | None, int | None]:
        """Authoritative (tier, current_lcd) for game_state from the player registry, or (None, None) if unavailable."""
        from ...container import get_container

        registry = get_container().player_registry
        player = await registry.get(player_id) if registry is not None else None
        if player is None:
            return None, None
        return player.lucidity.tier, player.lucidity.lcd

    async def send_initial_game_state(
        self,
        player_id: uuid.UUID,
        player: PlayerSnapshot,
        room_id: str,
        online_players: dict[uuid.UUID, dict[str, object]],
    ) -> None:
        """
        Send initial game_state event to a newly connected player.

        Args:
            player_id: The player's ID
            player: The player object
            room_id: The player's current room ID
            online_players: Online players dictionary
        """
        try:
            # Get room information
            room_data = await self._get_room_data_with_conversion(room_id)
            if room_data:
                logger.info(
                    "DEBUG: Room data",
                    room_id=room_id,
                    npcs=room_data.get("npcs", []),
                    occupant_count=room_data.get("occupant_count", 0),
                )

            # Get room occupants (players and NPCs) with grace period indicators
            occupants, player_names_list, npc_list = await self._process_occupants_with_grace_periods(
                room_id, online_players
            )
            # This viewer's own phantom hostiles (#625, #714) -- player-specific, so merged in
            # per-recipient here rather than being part of the room's real occupant data.
            viewer_phantoms = get_viewer_phantom_occupants(player_id, room_id)
            if viewer_phantoms:
                npc_list = [*npc_list, *viewer_phantoms]
                occupants = [*occupants, *(phantom["name"] for phantom in viewer_phantoms)]

            # This viewer's hallucinated exits (#626, #714) -- game_state is already a
            # single-recipient payload, so no fan-out is needed, just a direct override.
            if room_data is not None and lucidity_tier_cache.is_deranged(player_id):
                room_data["exits"] = dict.fromkeys(get_hallucinated_exits(room_id, str(player_id)), "?")

            # Get complete player data using PlayerService or fallback
            player_data_for_client = await self._get_player_data_for_client(player, player_id, room_id)

            # Get login grace period status
            login_grace_period_active, login_grace_period_remaining = self._get_login_grace_period_status(player_id)

            # Who this player is following (for title panel)
            following_for_client = await self._get_following_for_client(player_id)
            # Quest log (same shape as GET /api/players/{player_id}/quests); client can also refresh via that API
            quest_log = await self._get_quest_log_for_client(player_id)
            # Authoritative lucidity tier (#752): client relies on this, not client-inferred state
            lucidity_tier, current_lcd = await self._get_lucidity_for_client(player_id)
            game_state_data = {
                "player": player_data_for_client,
                "room": room_data,
                "occupants": occupants,
                "login_grace_period_active": login_grace_period_active,
                "login_grace_period_remaining": login_grace_period_remaining,
                "following": following_for_client,
                "quest_log": quest_log,
                "lucidity_tier": lucidity_tier,
                "current_lcd": current_lcd,
            }

            # BUGFIX: Populate room_data with structured player/NPC arrays for new UI
            if room_data:
                room_data["players"] = player_names_list
                room_data["npcs"] = npc_list
                # Keep backward compatibility
                room_data["occupants"] = occupants

            logger.debug(
                "Sending initial game state with structured occupants",
                occupants_count=len(occupants),
                players_count=len(player_names_list),
                npcs_count=len(npc_list),
            )

            game_state_event = build_event("game_state", game_state_data, player_id=player_id, room_id=room_id)

            # Send the event to the player
            await self.send_personal_message(player_id, game_state_event)
            logger.info("Sent initial game_state to player", player_id=player_id)

        except Exception as e:  # pylint: disable=broad-exception-caught  # noqa: B904  # Reason: Game state sending errors unpredictable, must handle gracefully
            logger.error("Error sending initial game_state to player", player_id=player_id, error=str(e), exc_info=True)
