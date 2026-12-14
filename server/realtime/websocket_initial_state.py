"""
WebSocket initial state preparation for MythosMUD real-time communication.

This module handles sending initial game state to connecting players.
"""

# pylint: disable=too-many-arguments,too-many-positional-arguments  # Reason: Initial state preparation requires many parameters for complete game state context

import uuid
from collections.abc import Mapping
from typing import TYPE_CHECKING, Protocol, cast

from fastapi import WebSocket
from starlette.websockets import WebSocketDisconnect

from ..models.room import Room
from ..structured_logging.enhanced_logging_config import get_logger
from ..utils.int_coercion import coerce_int
from .envelope import build_event
from .websocket_helpers import (
    convert_uuids_to_strings,
    get_occupant_names,
    get_player_and_room,
    prepare_player_data,
)

if TYPE_CHECKING:
    from ..models.player_snapshot import PlayerSnapshot
    from .connection_manager import ConnectionManager

logger = get_logger(__name__)


class _PlayerHandlerForOccupantsSnapshot(Protocol):  # pylint: disable=too-few-public-methods  # Reason: Protocol stub
    """Minimal player handler surface for sending occupants snapshots on connect."""

    async def send_occupants_snapshot_to_player(self, player_id: uuid.UUID, room_id: str) -> None:
        """Send a room occupants snapshot to one connected player."""
        ...  # pylint: disable=unnecessary-ellipsis  # Reason: Protocol stub body required by basedpyright


class _RealTimeEventHandlerForInitialState(Protocol):  # pylint: disable=too-few-public-methods  # Reason: Protocol stub
    """Minimal real-time event handler surface for initial WebSocket state."""

    player_handler: _PlayerHandlerForOccupantsSnapshot


class _RealTimeHandlerContainer(Protocol):
    """Minimal app.state.container shape for resolving the real-time event handler."""

    real_time_event_handler: _RealTimeEventHandlerForInitialState | None


class _AppWithState(Protocol):
    """Minimal FastAPI/Starlette app shape for reading ``state``."""

    state: object


class _AppStateForEventHandler(Protocol):
    """Minimal app.state shape for resolving the real-time event handler."""

    container: _RealTimeHandlerContainer | None
    event_handler: _RealTimeEventHandlerForInitialState | None


class _NpcOccupantDisplay(Protocol):
    """Minimal NPC instance shape for room occupant name display."""

    name: str


class _NpcLifecycleManagerForOccupants(Protocol):
    """Minimal lifecycle manager shape for listing NPC names in a room."""

    active_npcs: Mapping[str, _NpcOccupantDisplay]


class _ContainerWithNpcLifecycle(Protocol):
    """Minimal app.state.container shape for resolving the NPC lifecycle manager."""

    npc_lifecycle_manager: _NpcLifecycleManagerForOccupants | None


class _AppStateWithNpcLifecycle(Protocol):
    """Minimal app.state shape for resolving the NPC lifecycle manager."""

    container: _ContainerWithNpcLifecycle | None
    npc_lifecycle_manager: _NpcLifecycleManagerForOccupants | None


async def prepare_room_data_with_occupants(
    room: "Room | dict[str, object]", canonical_room_id: str, connection_manager: "ConnectionManager"
) -> tuple[dict[str, object], list[str]]:
    """Prepare room data and get occupant names."""
    room_occupants = await connection_manager.get_room_occupants(str(canonical_room_id))
    occupant_names = await get_occupant_names(room_occupants, str(canonical_room_id))

    room_data = room if isinstance(room, dict) else room.to_dict()
    room_data = await connection_manager.convert_room_players_uuids_to_names(room_data)
    room_data = cast(dict[str, object], convert_uuids_to_strings(room_data))

    return room_data, occupant_names


async def send_game_state_event_safely(
    websocket: WebSocket, game_state_event: dict[str, object], player_id_str: str
) -> bool:
    """
    Send game state event with proper error handling.

    Returns:
        True if should exit (WebSocket disconnected), False otherwise
    """
    from starlette.websockets import WebSocketState

    ws_state = getattr(websocket, "application_state", None)
    if ws_state == WebSocketState.DISCONNECTED:
        # WebSocket already disconnected - this is expected during cleanup, no need to warn
        logger.debug("WebSocket already disconnected, skipping game_state send", player_id=player_id_str)
        return True

    try:
        await websocket.send_json(game_state_event)
        return False
    except (RuntimeError, WebSocketDisconnect) as send_err:
        error_message = str(send_err)
        if "close message has been sent" in error_message or "Cannot call" in error_message:
            logger.warning(
                "WebSocket closed during send, exiting connection handler",
                player_id=player_id_str,
                error=error_message,
            )
            return True
        # WebSocketDisconnect means connection is closed
        if isinstance(send_err, WebSocketDisconnect):
            logger.debug("WebSocket disconnected during game state send", player_id=player_id_str)
            return True
        raise


async def _get_lucidity_for_client(player_id: uuid.UUID) -> tuple[str | None, int | None]:
    """Authoritative (tier, current_lcd) for game_state from the player registry, or (None, None) if unavailable."""
    from ..container import get_container

    registry = get_container().player_registry
    player = await registry.get(player_id) if registry is not None else None
    if player is None:
        return None, None
    return player.lucidity.tier, player.lucidity.lcd


async def send_initial_game_state(
    websocket: WebSocket, player_id: uuid.UUID, player_id_str: str, connection_manager: "ConnectionManager"
) -> tuple[str | None, bool]:
    """
    Send initial game state to connecting player.
    Returns tuple of (canonical_room_id, should_exit).
    """
    try:
        player, room, canonical_room_id = await get_player_and_room(player_id, player_id_str, connection_manager)
        if not player or not room or not canonical_room_id:
            return None, False

        room_typed = cast("Room | dict[str, object]", room)
        room_data, occupant_names = await prepare_room_data_with_occupants(
            room_typed, canonical_room_id, connection_manager
        )
        # Ensure the connecting player is always in occupants (they may not be in room_occupants yet)
        from .websocket_helpers import validate_occupant_name

        player_name = getattr(player, "name", None)
        if isinstance(player_name, str) and validate_occupant_name(player_name) and player_name not in occupant_names:
            occupant_names.append(player_name)

        player_data_for_client = await prepare_player_data(player, player_id, connection_manager)
        lucidity_tier, current_lcd = await _get_lucidity_for_client(player_id)

        game_state_event = build_event(
            "game_state",
            {
                "player": player_data_for_client,
                "room": room_data,
                "occupants": occupant_names,
                "occupant_count": len(occupant_names),
                "lucidity_tier": lucidity_tier,
                "current_lcd": current_lcd,
            },
            player_id=player_id_str,
            room_id=str(canonical_room_id),
        )

        should_exit = await send_game_state_event_safely(websocket, game_state_event, player_id_str)
        return canonical_room_id, should_exit

    except (AttributeError, KeyError, ValueError, TypeError, RuntimeError) as e:
        logger.error("Error sending initial game state", player_id=player_id, error=str(e), exc_info=True)
        return None, False


def _get_death_location_name(room: Room | dict[str, object]) -> str:
    """Extract death location name from room object or dict."""
    if isinstance(room, dict):
        name = room.get("name")
        return str(name) if name is not None else "The Spaces Between"
    from ..utils.room_utils import format_room_location

    return format_room_location(room) or "The Spaces Between"


def _usable_persisted_death_name(stored_name: object, stored_id: object, limbo_id: str) -> str | None:
    """Return persisted display name when it is not limbo/void."""
    if not isinstance(stored_name, str) or not stored_name.strip():
        return None
    if stored_name == "The Spaces Between" or limbo_id in (stored_id, stored_name):
        return None
    return stored_name


def _non_limbo_room_id(stored_id: object, limbo_id: str) -> str | None:
    """Return death_room_id when it is a non-empty, non-limbo string."""
    if not isinstance(stored_id, str) or not stored_id.strip() or stored_id == limbo_id:
        return None
    return stored_id


def _room_name_from_lookup(looked_up: object) -> str | None:
    """Extract a non-empty room name from a sync room lookup result."""
    if looked_up is None or hasattr(looked_up, "__await__"):
        return None
    from ..utils.room_utils import format_room_location

    return format_room_location(looked_up) or None


def _lookup_death_room_display_name(stored_id: str) -> str:
    """Resolve a death_room_id to a "Zone › Sub-zone › Room" string; never fall back to the raw id (#910)."""
    from ..container.async_persistence_access import get_container_async_persistence

    try:
        persistence = get_container_async_persistence()
        looked_up = persistence.get_room_by_id(stored_id) if persistence else None
        name = _room_name_from_lookup(looked_up)
        if name is not None:
            return name
    except AttributeError, TypeError, RuntimeError, ValueError:
        pass
    return "Unknown Location"


def _resolve_stored_death_location(
    player: "PlayerSnapshot", canonical_room_id: str, room: "Room | dict[str, object]"
) -> str:
    """Prefer persisted death room over current room (which is often limbo)."""
    from ..constants.spawn_defaults import LIMBO_ROOM_ID

    stats = player.get_stats() if hasattr(player, "get_stats") else {}
    usable_name = _usable_persisted_death_name(stats.get("death_location"), stats.get("death_room_id"), LIMBO_ROOM_ID)
    if usable_name is not None:
        return usable_name
    stored_id = _non_limbo_room_id(stats.get("death_room_id"), LIMBO_ROOM_ID)
    if stored_id is not None:
        return _lookup_death_room_display_name(stored_id)
    if str(canonical_room_id) == LIMBO_ROOM_ID:
        return "The Spaces Between"
    return _get_death_location_name(room)


async def _get_player_for_death_check(
    player_id: uuid.UUID, connection_manager: "ConnectionManager"
) -> tuple["PlayerSnapshot", str | None] | None:
    """Get player and updated room ID for death check."""
    from ..container.async_persistence_access import get_container_async_persistence

    async_persistence = get_container_async_persistence()
    fresh_player = await async_persistence.get_player_by_id(player_id)
    if fresh_player:
        canonical_room_id = str(fresh_player.current_room_id) if hasattr(fresh_player, "current_room_id") else None
        return fresh_player, canonical_room_id

    player_result = await connection_manager.get_player(player_id)
    if not player_result:
        return None
    return player_result, None


async def check_and_send_death_notification(  # pylint: disable=too-many-arguments,too-many-positional-arguments  # Reason: Death notification requires many parameters for context and notification logic
    websocket: WebSocket,
    player_id: uuid.UUID,
    player_id_str: str,
    canonical_room_id: str,
    room: "Room | dict[str, object]",
    connection_manager: "ConnectionManager",
) -> None:
    """Check if player is dead and send death notification if needed."""
    from ..constants.spawn_defaults import LIMBO_ROOM_ID

    player_result = await _get_player_for_death_check(player_id, connection_manager)
    if not player_result:
        return
    player, updated_room_id = player_result
    if updated_room_id:
        canonical_room_id = updated_room_id

    stats = player.get_stats() if hasattr(player, "get_stats") else {}
    current_dp = coerce_int(stats.get("current_dp"), default=20)

    # Only send death notification when player is actually dead (DP <= -10).
    # Do not send based on limbo alone: player must only be in limbo at -10 DP, so if they are
    # in limbo with DP > -10 that is an invalid state; avoid showing respawn modal at 0 DP.
    if current_dp <= -10:
        death_location_name = _resolve_stored_death_location(player, canonical_room_id, room)
        death_event = build_event(
            "player_died",
            {
                "player_id": player_id_str,
                "player_name": player.name,
                "death_location": death_location_name,
                "message": "You have died. The darkness claims you utterly.",
                "current_dp": current_dp,
            },
            player_id=player_id_str,
        )
        sent = await send_game_state_event_safely(websocket, death_event, player_id_str)
        if sent:
            return
        logger.info(
            "Sent death notification to player on login",
            player_id=player_id_str,
            current_dp=current_dp,
            in_limbo=str(canonical_room_id) == LIMBO_ROOM_ID,
            death_location=death_location_name,
        )


async def check_and_send_delirium_notification(player_id: uuid.UUID, player_id_str: str) -> None:
    """Re-send rescue_update(delirium) to a reconnecting player whose LCD is still <= -10.

    Mirrors check_and_send_death_notification: a player who disconnected mid-delirium (before
    respawn_player_from_delirium ran) would otherwise never see the client-side delirium modal
    again on reconnect. Targets only this player (send_rescue_update_event -> _dispatch_player_event
    delivers to a single player_id), never a room/broadcast.
    """
    _tier, current_lcd = await _get_lucidity_for_client(player_id)
    if current_lcd is not None and current_lcd <= -10:
        from ..services.lucidity_event_dispatcher import send_rescue_update_event

        await send_rescue_update_event(
            player_id=player_id_str,
            status="delirium",
            current_lcd=current_lcd,
            message="Your mind fractures completely. The sanitarium calls you back from the edge of madness...",
        )


def get_npc_lifecycle_manager_from_connection_manager(
    connection_manager: "ConnectionManager",
) -> _NpcLifecycleManagerForOccupants | None:
    """Resolve NPC lifecycle manager from connection manager app state."""
    app = cast(object | None, getattr(connection_manager, "app", None))
    if app is None:
        return None
    app_state = cast(_AppStateWithNpcLifecycle, cast(_AppWithState, app).state)
    # Prefer container, fallback to app.state for backward compatibility
    if app_state.container is not None:
        return app_state.container.npc_lifecycle_manager
    return app_state.npc_lifecycle_manager


async def add_npc_occupants_to_list(
    room: "Room", occupant_names: list[str], canonical_room_id: str, connection_manager: "ConnectionManager"
) -> None:
    """Add NPC occupants to the occupant names list."""
    npc_lifecycle_manager = get_npc_lifecycle_manager_from_connection_manager(connection_manager)
    if not npc_lifecycle_manager:
        return
    for npc_id in room.get_npcs():
        npc = npc_lifecycle_manager.active_npcs.get(npc_id)
        if npc is None:
            continue
        occupant_names.append(npc.name)
        logger.info(
            "Added NPC to room occupants display",
            npc_name=npc.name,
            npc_id=npc_id,
            room_id=canonical_room_id,
        )


async def prepare_initial_room_data(
    room: "Room | dict[str, object]", connection_manager: "ConnectionManager"
) -> dict[str, object]:
    """Prepare room data for initial state event."""
    room_data_for_update = room if isinstance(room, dict) else room.to_dict()
    room_data_for_update = await connection_manager.convert_room_players_uuids_to_names(room_data_for_update)
    return room_data_for_update


def _get_event_handler_from_app_host(
    host: "ConnectionManager | WebSocket",
) -> _RealTimeEventHandlerForInitialState | None:
    """Resolve real-time event handler from a connection manager or websocket app."""
    app = cast(object | None, getattr(host, "app", None))
    if app is None:
        return None
    app_state = cast(_AppStateForEventHandler, cast(_AppWithState, app).state)
    # Prefer container, fallback to app.state for backward compatibility
    if app_state.container is not None:
        return app_state.container.real_time_event_handler
    return app_state.event_handler


def get_event_handler_for_initial_state(
    connection_manager: "ConnectionManager", websocket: WebSocket
) -> _RealTimeEventHandlerForInitialState | None:
    """Get event handler from connection manager or websocket app state."""
    event_handler = _get_event_handler_from_app_host(connection_manager)
    if event_handler:
        return event_handler
    return _get_event_handler_from_app_host(websocket)


async def send_occupants_snapshot_if_needed(
    event_handler: _RealTimeEventHandlerForInitialState | None,
    room: "Room",
    player_id: uuid.UUID,
    player_id_str: str,
    canonical_room_id: str,
) -> None:
    """Send occupants snapshot if event handler is available (include connecting player via ensure_player_included)."""
    if not event_handler or not room:
        return
    # Always send snapshot so connecting player is included (they may not be in room._players yet)
    await event_handler.player_handler.send_occupants_snapshot_to_player(player_id, str(canonical_room_id))
    logger.debug(
        "Sent room_occupants event to connecting player",
        player_id=player_id_str,
        room_id=str(canonical_room_id),
    )


async def send_initial_room_state(
    websocket: WebSocket,
    player_id: uuid.UUID,
    player_id_str: str,
    canonical_room_id: str,
    connection_manager: "ConnectionManager",
) -> None:
    """Send initial room state and occupants snapshot to connecting player."""
    try:
        from ..container.async_persistence_access import get_container_async_persistence

        async_persistence = get_container_async_persistence()
        room = async_persistence.get_room_by_id(canonical_room_id)
        if not room:
            return

        room_occupants = await connection_manager.get_room_occupants(str(canonical_room_id))
        occupant_names = await get_occupant_names(room_occupants, canonical_room_id)
        await add_npc_occupants_to_list(room, occupant_names, canonical_room_id, connection_manager)
        # Ensure the connecting player is in occupants (they may not be in room_occupants yet)
        from .websocket_helpers import validate_occupant_name

        connecting_player = await connection_manager.get_player(player_id)
        if connecting_player:
            player_name = connecting_player.name
            if validate_occupant_name(player_name) and player_name not in occupant_names:
                occupant_names.append(player_name)

        room_data_for_update = await prepare_initial_room_data(room, connection_manager)

        initial_state = build_event(
            "room_update",
            {"room": room_data_for_update, "entities": [], "occupants": occupant_names},
            player_id=player_id_str,
        )
        if await send_game_state_event_safely(websocket, initial_state, player_id_str):
            return
        logger.debug(
            "Sent initial room state to connecting player", player_id=player_id_str, occupants_sent=occupant_names
        )

        event_handler = get_event_handler_for_initial_state(connection_manager, websocket)
        await send_occupants_snapshot_if_needed(event_handler, room, player_id, player_id_str, canonical_room_id)

    except (AttributeError, KeyError, ValueError, TypeError, RuntimeError) as e:
        logger.error("Error sending initial room state", player_id=player_id, error=str(e), exc_info=True)
