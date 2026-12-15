# test_websocket_handler_commands.py

> 48 nodes

## Key Concepts

- **test_websocket_handler_commands.py** (41 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **asyncio** (18 connections)
- **Path** (11 connections)
- **resolve_websocket_connection_manager()** (10 connections) — `server/realtime/websocket_handler_commands.py`
- **_run_game_command_with_unified_result()** (10 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **validate_player_and_persistence()** (9 connections) — `server/realtime/websocket_handler_commands.py`
- **_attach_room_state_to_result()** (8 connections) — `server/realtime/websocket_handler_commands.py`
- **parse_game_command_tokens()** (8 connections) — `server/realtime/websocket_handler_commands.py`
- **_player_cm()** (7 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **test_command_response_keeps_system_error_from_command_error()** (7 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **_resolve_get_room_state_callable()** (6 connections) — `server/realtime/websocket_handler_commands.py`
- **test_command_response_carries_the_handlers_segments_untouched()** (6 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **test_command_response_defaults_to_command_output_category()** (6 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **test_command_response_keeps_a_handler_supplied_category()** (6 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **test_process_websocket_command_attaches_room_state()** (6 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **test_process_websocket_command_room_state_get_room_fails_softly()** (6 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **test_room_broadcast_defaults_to_command_output_category()** (6 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **test_room_broadcast_uses_broadcast_category_override()** (6 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **test_process_websocket_command_room_changed_no_player_handler_skips_room_state()** (5 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **_cm_with_player_and_app()** (4 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **test_handle_game_command_broadcasts_when_result_requests()** (4 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **test_process_websocket_command_player_not_found_is_system_error()** (4 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **test_validate_player_and_persistence_missing_room_attr()** (4 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- **_invoke_get_room_state_event()** (3 connections) — `server/realtime/websocket_handler_commands.py`
- **test_attach_room_state_to_result_adds_room_state_when_available()** (3 connections) — `server/tests/unit/realtime/test_websocket_handler_commands.py`
- *... and 23 more nodes in this community*

## Relationships

- [test_websocket_handler_core.py](test_websocket_handler_core.py.md) (13 shared connections)
- [ErrorType](ErrorType.md) (9 shared connections)
- [MessageCategory](MessageCategory.md) (7 shared connections)
- [command_error](command_error.md) (3 shared connections)
- [.state](state.md) (2 shared connections)
- [event_handler.py](event_handler.py.md) (1 shared connections)
- [AttributeError](AttributeError.md) (1 shared connections)
- [test_websocket_handler_validation_errors.py](test_websocket_handler_validation_errors.py.md) (1 shared connections)
- [object](object.md) (1 shared connections)

## Source Files

- `server/realtime/websocket_handler_commands.py`
- `server/tests/unit/realtime/test_websocket_handler_commands.py`

## Audit Trail

- EXTRACTED: 132 (94%)
- INFERRED: 9 (6%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*