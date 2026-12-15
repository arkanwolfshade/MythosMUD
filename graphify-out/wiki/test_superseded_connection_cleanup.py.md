# test_superseded_connection_cleanup.py

> 30 nodes

## Key Concepts

- **test_superseded_connection_cleanup.py** (12 connections) — `server/tests/unit/realtime/test_superseded_connection_cleanup.py`
- **_cleanup()** (10 connections) — `server/tests/unit/realtime/test_superseded_connection_cleanup.py`
- **_FakeManager** (9 connections) — `server/tests/unit/realtime/test_superseded_connection_cleanup.py`
- **cleanup_websocket_connection()** (8 connections) — `server/realtime/websocket_handler_connection.py`
- **send_welcome_event()** (6 connections) — `server/realtime/websocket_handler_connection.py`
- **UUID** (6 connections)
- **test_a_handler_with_no_live_socket_left_still_cleans_up()** (5 connections) — `server/tests/unit/realtime/test_superseded_connection_cleanup.py`
- **AsyncPersistenceRoomLookup** (4 connections) — `server/realtime/websocket_handler_connection.py`
- **PlayerDisconnectService** (4 connections) — `server/realtime/websocket_handler_connection.py`
- **_is_superseded()** (4 connections) — `server/realtime/websocket_handler_connection.py`
- **test_a_handler_whose_own_socket_is_still_registered_tears_the_player_down()** (4 connections) — `server/tests/unit/realtime/test_superseded_connection_cleanup.py`
- **test_a_superseded_handler_leaves_the_live_session_alone()** (4 connections) — `server/tests/unit/realtime/test_superseded_connection_cleanup.py`
- **test_callers_without_a_connection_id_keep_the_legacy_behaviour()** (4 connections) — `server/tests/unit/realtime/test_superseded_connection_cleanup.py`
- **asyncio** (4 connections)
- **UUID** (4 connections)
- **.on_player_disconnect()** (2 connections) — `server/realtime/websocket_handler_connection.py`
- **.has_websocket_connection()** (2 connections) — `server/tests/unit/realtime/test_superseded_connection_cleanup.py`
- **.__init__()** (2 connections) — `server/tests/unit/realtime/test_superseded_connection_cleanup.py`
- **Protocol** (2 connections)
- **WebSocket** (2 connections)
- **.get_room_by_id()** (1 connections) — `server/realtime/websocket_handler_connection.py`
- **Send welcome event to the client. Returns: True if successful, False if…** (1 connections) — `server/realtime/websocket_handler_connection.py`
- **Notify subsystems when a WebSocket session ends for a player.** (1 connections) — `server/realtime/websocket_handler_connection.py`
- **Narrow persistence surface for loading ``Room`` by id in the WS handler.** (1 connections) — `server/realtime/websocket_handler_connection.py`
- **True when this handler's socket is no longer registered but the player has a…** (1 connections) — `server/realtime/websocket_handler_connection.py`
- *... and 5 more nodes in this community*

## Relationships

- [test_websocket_initial_state.py](test_websocket_initial_state.py.md) (9 shared connections)
- [ErrorType](ErrorType.md) (2 shared connections)
- [ConnectionManager](ConnectionManager.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [AttributeError](AttributeError.md) (1 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)

## Source Files

- `server/realtime/websocket_handler_connection.py`
- `server/tests/unit/realtime/test_superseded_connection_cleanup.py`

## Audit Trail

- EXTRACTED: 59 (95%)
- INFERRED: 3 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*