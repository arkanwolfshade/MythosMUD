"""
Player presence tracking helper for connection manager.

This module provides helper functions for tracking player connections
and disconnections, extracting common logic from ConnectionManager.
"""

import time
import uuid
from collections.abc import Mapping
from typing import Any, Protocol, cast

from ..constants.instance_rooms import PENDING_INSTANCE_ID
from ..exceptions import DatabaseError
from ..game.effect_store import clear_instance_scoped_effects
from ..game.instance_manager import Instance, InstanceContentLifecycle, InstanceManager, template_id_of
from ..game.instance_state import QuestResetter, clear_lost_instance_items, place_in_instance, restart_instance_run
from ..game.player_registry import PlayerRegistry
from ..models.corruption import compute_tier
from ..models.player_snapshot import PlayerSnapshot
from ..models.room import Room
from ..structured_logging.enhanced_logging_config import get_logger
from ..utils.int_coercion import coerce_int
from .disconnect_catchup import CatchupManager, CatchupPlayer, build_catchup_message
from .disconnect_grace_period import start_grace_period
from .envelope import build_event
from .player_connection_setup import handle_new_connection_setup
from .player_disconnect_handlers import (
    InstanceFlushOwner,
    _cleanup_player_references,
    _collect_disconnect_keys,
    _remove_player_from_online_tracking,
    flush_departing_tutorial_instance,
    handle_player_disconnect_broadcast,
)
from .player_presence_utils import extract_player_name, get_player_position

logger = get_logger(__name__)


class RoomLookup(Protocol):  # pylint: disable=too-few-public-methods  # Reason: single-method structural type
    """Anything that resolves a room id to a Room (AsyncPersistenceLayer)."""

    def get_room_by_id(self, room_id: str) -> Room | None:
        """The room, or None if unknown."""
        ...  # pylint: disable=unnecessary-ellipsis  # Reason: basedpyright needs a stub body for a non-None return


class _RoomLookupOwner(Protocol):  # pylint: disable=too-few-public-methods  # Reason: single-attribute structural type
    """The ConnectionManager's room source, as the tutorial re-entry repair reads it."""

    @property
    def async_persistence(self) -> RoomLookup | None:
        """Persistence used for room lookups (None in some tests)."""
        ...  # pylint: disable=unnecessary-ellipsis  # Reason: basedpyright needs a stub body for a non-None return


def _warm_corruption_tier_cache(player_id: uuid.UUID, player: PlayerSnapshot) -> None:
    """Populate `corruption_tier_cache` from the player's stored value on connect (#815).

    Mirrors the existing clear on disconnect (`connection_disconnection.py:214`). The cache has
    exactly one writer otherwise -- `CorruptionService.apply_corruption_adjustment` -- so a
    player who connects without having triggered an adjustment this session would otherwise read
    back as the `pure` miss-default regardless of their real tier, which can misreport a tier
    crossing on their next adjustment. No tick-loop backstop is needed alongside this: corruption
    has a single enforced write path, so nothing but a bug could cause further drift.
    """
    # Inline import: corruption_tier_cache is a service; importing it at module scope from
    # realtime risks the same cycle the disconnect-side clear already sidesteps this way.
    from ..services.corruption_tier_cache import corruption_tier_cache

    stats = player.get_stats()
    corruption_value = coerce_int(stats.get("corruption", 0), default=0)
    corruption_tier_cache.set_tier(player_id, compute_tier(corruption_value))


async def _disconnect_during_rest_is_intentional(player_id: uuid.UUID, manager: Any) -> bool:
    """
    Exit-/rest starts a countdown before intentional_disconnects is marked.

    If the client drops the WebSocket mid-countdown (SPA navigate, tab close, E2E
    spaFallback), treat it as intentional logout: cancel the countdown and skip
    linkdead grace. Otherwise Occupants show Sitting+(linkdead) for 30s.
    """
    # Inline import: rest_command <-> realtime cycle (same pattern as combat_handler).
    from ..commands.rest_command import cancel_rest_countdown, is_player_resting

    resting = getattr(manager, "resting_players", None)
    if not isinstance(resting, dict) or not is_player_resting(player_id, manager):
        return False

    logger.info("WS closed during /rest countdown; treating as intentional logout", player_id=player_id)
    await cancel_rest_countdown(player_id, manager)
    return True


async def _resolve_intentional_disconnect(player_id: uuid.UUID, manager: Any) -> bool:
    """True if disconnect was intentional logout or mid-/rest Exit countdown."""
    # A dropped socket breaks a /ground ritual for both participants (#713); it is not a logout.
    from ..commands.ground_channel import cancel_ground_channel

    # Reason: DYNAMIC_DISPATCH - manager is Any per this function's own parameter.
    # Appropriate because: same unsuppressed convention as this function's own signature; the callee takes object.
    await cancel_ground_channel(player_id, manager)  # pyright: ignore[reportAny]
    if player_id in getattr(manager, "intentional_disconnects", set()):
        return True
    return await _disconnect_during_rest_is_intentional(player_id, manager)


def _build_player_info(
    player_id: Any,
    player: Any,
    connection_type: str,
    manager: Any,
    is_new_connection: bool,
) -> dict[str, Any]:
    """
    Build or update player info dictionary for connection tracking.

    Args:
        player_id: The player's ID
        player: The player object
        connection_type: Type of connection
        manager: ConnectionManager instance
        is_new_connection: Whether this is a new connection

    Returns:
        Dictionary with player connection info
    """
    position = get_player_position(player, player_id)
    player_name = extract_player_name(player, player_id)

    player_info: dict[str, Any] = {
        "player_id": player_id,
        "player_name": player_name,
        "level": getattr(player, "level", 1),
        "current_room_id": getattr(player, "current_room_id", None),
        "connected_at": time.time(),
        "connection_types": set(),
        "total_connections": 0,
        "position": position,
    }

    if not is_new_connection:
        existing_info = manager.online_players[player_id]
        player_info["connected_at"] = existing_info.get("connected_at", time.time())
        existing_types = existing_info.get("connection_types", set())
        player_info["connection_types"] = existing_types if isinstance(existing_types, set) else set()
        player_info["position"] = existing_info.get("position", player_info["position"])

    connection_types_for_player = player_info["connection_types"]
    if isinstance(connection_types_for_player, set):
        connection_types_for_player.add(connection_type)
    player_info["total_connections"] = len(manager.player_websockets.get(player_id, []))

    return player_info


def _resolve_room_id(player: Any, manager: Any) -> str | None:
    """
    Resolve canonical room ID from player's current_room_id.

    Args:
        player: The player object
        manager: ConnectionManager instance

    Returns:
        Canonical room ID or None
    """
    room_id = getattr(player, "current_room_id", None)
    if not manager.async_persistence or not room_id:
        return room_id

    room = manager.async_persistence.get_room_by_id(room_id)
    if room and getattr(room, "id", None):
        return cast(str, room.id)

    return cast(str | None, room_id)


async def _resolve_room_id_for_tutorial_reconnect(player: Any, manager: Any) -> str | None:
    """
    Place tutorial players in a live tutorial instance on (re)entry and return its first room.

    A player whose instance was flushed (real logout, server restart) gets a fresh one. A player
    saved in a template room with no instance at all (stranded there by the old template-room
    leaks) is sent back through a fresh instance of that template too.

    Returns:
        First room ID if tutorial player, None to fall back to normal resolution
    """
    from ..game.player_creation_service import TUTORIAL_TEMPLATE_ID

    player_obj = cast(PlayerSnapshot, player)
    instance_id = player_obj.tutorial_instance_id
    rooms = cast(_RoomLookupOwner, manager).async_persistence
    template_id = TUTORIAL_TEMPLATE_ID if player_obj.tutorial_instance_id else _stranded_template_id(player_obj, rooms)
    if not template_id:
        return None

    services = _tutorial_instance_services(player_obj, cast(object, manager))
    if services is None:
        return None
    instance_manager, content_service, quest_service = services

    instance = instance_manager.get_instance(instance_id) if instance_id else None
    if instance is not None and player_obj.current_room_id in instance.rooms:
        # Live instance and the player is inside it (a grace-period reconnect): resume where they were.
        return player_obj.current_room_id
    restarted = False
    container = _container_services(cast(object, manager))
    registry = container.player_registry if container is not None else None
    if instance is None:
        instance, restarted = await _start_fresh_instance(
            player_obj, instance_manager, content_service, quest_service, template_id, instance_id, registry
        )

    first_room_id = instance_manager.get_first_room_id(instance.instance_id)
    if not first_room_id:
        logger.warning("Tutorial instance has no rooms", instance_id=instance.instance_id)
        return None

    setattr(player, "current_room_id", first_room_id)  # noqa: B010  # Reason: SQLAlchemy column
    await place_in_instance(registry, player_obj, first_room_id)
    if restarted:
        await clear_lost_instance_items(registry, player_obj)
    return first_room_id


def _tutorial_instance_services(
    player: PlayerSnapshot, manager: object
) -> tuple[InstanceManager, InstanceContentLifecycle | None, QuestResetter | None] | None:
    """The container's instance manager, content and quest services for a tutorial (re)entry, or None (logged)."""
    services = _container_services(manager)
    if services is None or services.instance_manager is None:
        logger.warning("InstanceManager not available for tutorial reconnect", player_id=player.player_id)
        return None
    return services.instance_manager, services.instance_content_service, services.quest_service


def _stranded_template_id(player: PlayerSnapshot, persistence: RoomLookup | None) -> str | None:
    """instance_template_id of the player's saved room if it is a template room, else None."""
    room_id = player.current_room_id
    if persistence is None or not room_id:
        return None
    return template_id_of(persistence.get_room_by_id(room_id))


async def _start_fresh_instance(
    player: PlayerSnapshot,
    instance_manager: InstanceManager,
    content: InstanceContentLifecycle | None,
    quests: QuestResetter | None,
    template_id: str,
    lost_instance_id: str | None,
    registry: PlayerRegistry | None,
) -> tuple[Instance, bool]:
    """Create and populate a new instance for the player and record it on them; True if the run restarted.

    ``lost_instance_id`` is the instance the player had before, if any. A real one that no longer
    exists means a restart (logout, server restart), so the run starts over: its effects are cleared
    and DP, lucidity and the instance's quests are reset (corruption stays); the caller clears what
    the old instance handed the player once its save has committed. The pending marker (new
    character) and None (stranded in a template) mean there is nothing to reset.
    """
    instance = instance_manager.create_instance(template_id=template_id, owner_player_id=player.player_id)
    if content is not None:
        await content.populate(instance)
    cleared = 0
    restarted = bool(lost_instance_id) and lost_instance_id != PENDING_INSTANCE_ID
    if restarted:
        cleared = await clear_instance_scoped_effects(registry, uuid.UUID(str(player.player_id)))
        # Quest offers are keyed by the template's stable room ids, not this instance's prefixed ones.
        stable_room_ids = [room_id.removeprefix(f"{instance.instance_id}_") for room_id in instance.rooms]
        await restart_instance_run(player, stable_room_ids, quests, registry)
    logger.info(
        "Tutorial instance missing on (re)entry, created a fresh one",
        player_id=player.player_id,
        lost_instance_id=lost_instance_id,
        instance_id=instance.instance_id,
        template_id=template_id,
        effects_cleared=cleared,
    )
    setattr(player, "tutorial_instance_id", instance.instance_id)  # noqa: B010  # Reason: SQLAlchemy column
    return instance, restarted


class _InstanceServices(Protocol):  # pylint: disable=too-few-public-methods  # Reason: attribute-only structural type
    """The slice of the app container the tutorial reconnect path reads."""

    instance_manager: InstanceManager | None
    instance_content_service: InstanceContentLifecycle | None
    quest_service: QuestResetter | None
    player_registry: PlayerRegistry | None


def _container_services(manager: object) -> _InstanceServices | None:
    """The app container's instance services, reached through the ConnectionManager (app.state.container), or None."""
    app = cast(object | None, getattr(manager, "app", None))
    state = cast(object | None, getattr(app, "state", None))
    return cast("_InstanceServices | None", getattr(state, "container", None))


class _GraceReconnectManager(CatchupManager, Protocol):  # pylint: disable=too-few-public-methods
    """The slice of ConnectionManager needed to send the reconnect catch-up message (#297)."""

    sequence_counter: int

    async def send_personal_message(  # pylint: disable=missing-function-docstring  # Reason: Protocol stub (PEP 544)
        self, player_id: uuid.UUID, event: Mapping[str, object]
    ) -> object: ...


async def _send_grace_reconnect_catchup(
    player_id: uuid.UUID, player: CatchupPlayer, manager: _GraceReconnectManager
) -> None:
    """Tell a disconnect-grace reconnect what they missed, if anything (#297)."""
    message = build_catchup_message(player_id, player, manager)
    if not message:
        return
    try:
        event = build_event("command_response", {"result": message}, player_id=player_id, connection_manager=manager)
        _ = await manager.send_personal_message(player_id, event)
    except (AttributeError, RuntimeError, ValueError, TypeError) as e:
        logger.debug("Could not send grace reconnect catch-up", player_id=player_id, error=str(e))


async def track_player_connected_impl(
    player_id: uuid.UUID,
    player: PlayerSnapshot,
    connection_type: str,
    manager: Any,  # ConnectionManager
) -> None:
    """
    Track when a player connects.

    Args:
        player_id: The player's ID
        player: The player object
        connection_type: Type of connection
        manager: ConnectionManager instance
    """
    try:
        is_new_connection = player_id not in manager.online_players
        # Disconnect grace keeps the player in online_players; reconnect must still run enter setup
        # so peers receive player_entered_game (E2E enter assertions and Occupants refresh).
        in_disconnect_grace = player_id in getattr(manager, "grace_period_players", {})
        needs_enter_setup = is_new_connection or in_disconnect_grace

        player_info = _build_player_info(player_id, player, connection_type, manager, is_new_connection)

        manager.online_players[player_id] = player_info
        manager.mark_player_seen(player_id)
        _warm_corruption_tier_cache(player_id, player)

        if needs_enter_setup:
            if in_disconnect_grace:
                # Must run before cancel_grace_period (caller runs it right after this returns)
                # tears down the snapshot this reads (#297).
                await _send_grace_reconnect_catchup(player_id, player, cast(_GraceReconnectManager, manager))
            room_id = await _resolve_room_id_for_tutorial_reconnect(player, manager)
            if not room_id:
                room_id = _resolve_room_id(player, manager)
            if room_id:
                await handle_new_connection_setup(player_id, player, room_id, manager)
            logger.info(
                "Player presence tracked as connected (new connection)",
                player_id=player_id,
                reconnect_from_grace=in_disconnect_grace,
            )
        else:
            logger.info(
                "Player additional connection tracked",
                player_id=player_id,
                connection_type=connection_type,
            )

    except (DatabaseError, AttributeError) as e:
        logger.error("Error tracking player connection", error=str(e), exc_info=True)


async def broadcast_connection_message_impl(
    player_id: Any,
    player: Any,  # Player
    manager: Any,  # ConnectionManager
) -> None:
    """Broadcast a connection message for a player who is already tracked as online."""
    try:
        room_id = getattr(player, "current_room_id", None)
        if manager.async_persistence and room_id:
            room = manager.async_persistence.get_room_by_id(room_id)
            if room and getattr(room, "id", None):
                room_id = room.id

        if room_id:
            logger.debug(
                "Player already tracked as online, skipping duplicate connection message",
                player_id=player_id,
            )

    except (DatabaseError, AttributeError) as e:
        logger.error(
            "Error broadcasting connection message",
            player_id=player_id,
            error=str(e),
            exc_info=True,
        )


def _should_skip_disconnect(player_id: uuid.UUID, manager: Any, connection_type: str | None) -> bool:
    """
    Check if player disconnection should be skipped.

    Args:
        player_id: The player's ID
        manager: ConnectionManager instance
        connection_type: Type of connection being disconnected

    Returns:
        True if disconnection should be skipped, False otherwise
    """
    has_websocket = manager.has_websocket_connection(player_id)
    if has_websocket and connection_type:
        logger.info(
            "Player still has connections, not fully disconnecting",
            player_id=player_id,
            disconnected_connection_type=connection_type,
        )
        return True
    return False


async def _acquire_disconnect_lock(player_id: uuid.UUID, manager: Any) -> bool:
    """
    Acquire disconnect lock and mark player as disconnecting.

    Args:
        player_id: The player's ID
        manager: ConnectionManager instance

    Returns:
        True if lock acquired successfully, False if already disconnecting
    """
    # Prevent duplicate disconnect events
    if player_id in manager.disconnecting_players:
        logger.warning(
            "Player was stuck in disconnecting_players, force clearing to allow disconnect",
            player_id=player_id,
        )
        async with manager.disconnect_lock:
            manager.disconnecting_players.discard(player_id)

    # Acquire lock and double-check
    async with manager.disconnect_lock:
        if player_id in manager.disconnecting_players:
            logger.debug(
                "DEBUG: Player already being disconnected (post-lock check), skipping duplicate event",
                player_id=player_id,
            )
            return False

        # Mark player as being disconnected
        manager.disconnecting_players.add(player_id)
        logger.debug("DEBUG: Marked player as disconnecting", player_id=player_id)
        return True


async def track_player_disconnected_impl(
    player_id: uuid.UUID,
    manager: Any,  # ConnectionManager
    connection_type: str | None = None,
) -> None:
    """
    Track when a player disconnects.

    For unintentional disconnects (connection loss), starts a 30-second grace period.
    For intentional disconnects (via /rest or /quit), performs immediate cleanup.

    Args:
        player_id: The player's ID
        connection_type: Type of connection being disconnected
        manager: ConnectionManager instance
    """
    try:
        # Check if player has any remaining connections
        if _should_skip_disconnect(player_id, manager, connection_type):
            return

        # Acquire lock and mark as disconnecting
        if not await _acquire_disconnect_lock(player_id, manager):
            return

        # Intentional logout (or mid-/rest Exit) skips linkdead grace
        is_intentional = await _resolve_intentional_disconnect(player_id, manager)

        if is_intentional:
            # Intentional disconnect - perform immediate cleanup (no grace period)
            logger.info(
                "Intentional disconnect detected, skipping grace period",
                player_id=player_id,
            )

            # Remove from intentional disconnects set
            manager.intentional_disconnects.discard(player_id)

            # Resolve player
            pl = await manager._get_player(player_id)  # pylint: disable=protected-access  # Reason: Accessing protected member _get_player is necessary for player presence tracking implementation, this is part of the internal API
            room_id: str | None = getattr(pl, "current_room_id", None) if pl else None
            player_name: str = extract_player_name(pl, player_id) if pl else "Unknown Player"

            # Collect all keys to remove
            keys_to_remove, keys_to_remove_str = _collect_disconnect_keys(player_id, pl)

            # Handle disconnect broadcast
            await handle_player_disconnect_broadcast(player_id, player_name, room_id, manager)

            # Remove player from online tracking
            _remove_player_from_online_tracking(keys_to_remove, keys_to_remove_str, manager)

            # Clean up ghost players
            manager._cleanup_ghost_players()  # pylint: disable=protected-access  # Reason: Accessing protected member _cleanup_ghost_players is necessary for player presence tracking implementation, this is part of the internal API

            await flush_departing_tutorial_instance(cast(PlayerSnapshot | None, pl), cast(InstanceFlushOwner, manager))
            # Clean up remaining references
            _cleanup_player_references(player_id, manager)

            logger.info(
                "Player presence tracked as disconnected (intentional)",
                player_id=player_id,
            )
        else:
            # Unintentional disconnect - start grace period
            logger.info(
                "Unintentional disconnect detected, starting grace period",
                player_id=player_id,
            )

            # Start grace period (player will remain in-game for 30 seconds)
            await start_grace_period(player_id, manager)

            logger.info("Grace period started for disconnected player", player_id=player_id)

    except (DatabaseError, AttributeError) as e:
        logger.error("Error tracking player disconnection", error=str(e), exc_info=True)
    finally:
        # Always remove player from disconnecting set
        async with manager.disconnect_lock:
            manager.disconnecting_players.discard(player_id)
