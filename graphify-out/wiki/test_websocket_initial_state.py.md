# test_websocket_initial_state.py

> 115 nodes

## Key Concepts

- **test_websocket_initial_state.py** (52 connections) — `server/tests/unit/realtime/test_websocket_initial_state.py`
- **websocket_initial_state.py** (49 connections) — `server/realtime/websocket_initial_state.py`
- **asyncio** (26 connections)
- **websocket_handler_connection.py** (24 connections) — `server/realtime/websocket_handler_connection.py`
- **send_initial_room_state()** (20 connections) — `server/realtime/websocket_initial_state.py`
- **send_initial_game_state()** (19 connections) — `server/realtime/websocket_initial_state.py`
- **check_and_send_death_notification()** (15 connections) — `server/realtime/websocket_initial_state.py`
- **get_occupant_names()** (11 connections) — `server/realtime/websocket_helpers.py`
- **setup_initial_connection_state()** (10 connections) — `server/realtime/websocket_handler_connection.py`
- **check_and_send_delirium_notification()** (10 connections) — `server/realtime/websocket_initial_state.py`
- **get_event_handler_for_initial_state()** (10 connections) — `server/realtime/websocket_initial_state.py`
- **send_game_state_event_safely()** (10 connections) — `server/realtime/websocket_initial_state.py`
- **prepare_room_data_with_occupants()** (9 connections) — `server/realtime/websocket_initial_state.py`
- **send_occupants_snapshot_if_needed()** (9 connections) — `server/realtime/websocket_initial_state.py`
- **UUID** (9 connections)
- **add_npc_occupants_to_list()** (8 connections) — `server/realtime/websocket_initial_state.py`
- **_resolve_stored_death_location()** (7 connections) — `server/realtime/websocket_initial_state.py`
- **_container_with_lucidity()** (7 connections) — `server/tests/unit/realtime/test_websocket_initial_state.py`
- **_RealTimeEventHandlerForInitialState** (6 connections) — `server/realtime/websocket_initial_state.py`
- **test_check_and_send_death_notification_location_display()** (6 connections) — `server/tests/unit/realtime/test_websocket_initial_state.py`
- **test_send_initial_game_state_includes_lucidity_tier()** (6 connections) — `server/tests/unit/realtime/test_websocket_initial_state.py`
- **test_send_initial_game_state_no_lucidity_row()** (6 connections) — `server/tests/unit/realtime/test_websocket_initial_state.py`
- **_get_event_handler_from_app_host()** (5 connections) — `server/realtime/websocket_initial_state.py`
- **_get_lucidity_for_client()** (5 connections) — `server/realtime/websocket_initial_state.py`
- **_get_player_for_death_check()** (5 connections) — `server/realtime/websocket_initial_state.py`
- *... and 90 more nodes in this community*

## Relationships

- [test_websocket_helpers.py](test_websocket_helpers.py.md) (11 shared connections)
- [Protocol](Protocol.md) (10 shared connections)
- [websocket_helpers.py](websocket_helpers.py.md) (10 shared connections)
- [test_superseded_connection_cleanup.py](test_superseded_connection_cleanup.py.md) (9 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (9 shared connections)
- [ErrorType](ErrorType.md) (7 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (6 shared connections)
- [player_event_handlers_respawn_room.py](player_event_handlers_respawn_room.py.md) (4 shared connections)
- [mock_connection_manager](mock_connection_manager.md) (4 shared connections)
- [AttributeError](AttributeError.md) (3 shared connections)
- [ConnectionManager](ConnectionManager.md) (3 shared connections)
- [event_types.py](event_types.py.md) (3 shared connections)

## Source Files

- `server/realtime/websocket_handler_connection.py`
- `server/realtime/websocket_helpers.py`
- `server/realtime/websocket_initial_state.py`
- `server/tests/unit/realtime/test_websocket_initial_state.py`

## Audit Trail

- EXTRACTED: 301 (97%)
- INFERRED: 10 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*