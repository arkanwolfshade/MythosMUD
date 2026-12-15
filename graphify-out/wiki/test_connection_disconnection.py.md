# test_connection_disconnection.py

> 100 nodes

## Key Concepts

- **test_connection_disconnection.py** (46 connections) — `server/tests/unit/realtime/test_connection_disconnection.py`
- **connection_disconnection.py** (28 connections) — `server/realtime/connection_disconnection.py`
- **_DisconnectConnectionManager** (22 connections) — `server/realtime/connection_disconnection.py`
- **cleanup_websocket_disconnect()** (19 connections) — `server/realtime/connection_disconnection.py`
- **asyncio** (18 connections)
- **UUID** (16 connections)
- **_cleanup_player_data()** (13 connections) — `server/realtime/connection_disconnection.py`
- **disconnect_all_websockets_impl()** (13 connections) — `server/realtime/connection_disconnection.py`
- **_cleanup_room_subscriptions()** (12 connections) — `server/realtime/connection_disconnection.py`
- **disconnect_connection_by_id_impl()** (12 connections) — `server/realtime/connection_disconnection.py`
- **_track_disconnect_if_needed()** (12 connections) — `server/realtime/connection_disconnection.py`
- **_cleanup_fully_disconnected_player()** (10 connections) — `server/realtime/connection_disconnection.py`
- **force_disconnect_player_impl()** (10 connections) — `server/realtime/connection_disconnection.py`
- **_apply_disconnect_side_effects()** (9 connections) — `server/realtime/connection_disconnection.py`
- **_after_the_dead_connection_cleanup()** (7 connections) — `server/tests/unit/realtime/test_connection_disconnection.py`
- **_close_and_untrack_websockets()** (6 connections) — `server/realtime/connection_disconnection.py`
- **_disconnect_single_websocket()** (6 connections) — `server/realtime/connection_disconnection.py`
- **_is_non_intentional_force_disconnect()** (6 connections) — `server/realtime/connection_disconnection.py`
- **_disconnect_websocket_by_connection_id()** (5 connections) — `server/realtime/connection_disconnection.py`
- **test_a_drop_the_dead_connection_cleanup_got_to_first_is_still_tracked_while_the_player_is_online()** (5 connections) — `server/tests/unit/realtime/test_connection_disconnection.py`
- **_cleanup_connection_tracking()** (4 connections) — `server/realtime/connection_disconnection.py`
- **test_a_drop_for_a_player_who_is_not_online_is_not_tracked()** (4 connections) — `server/tests/unit/realtime/test_connection_disconnection.py`
- **test_a_drop_that_was_already_processed_is_not_tracked_twice()** (4 connections) — `server/tests/unit/realtime/test_connection_disconnection.py`
- **test_a_player_who_has_already_reconnected_is_left_alone()** (4 connections) — `server/tests/unit/realtime/test_connection_disconnection.py`
- **test_cleanup_websocket_disconnect()** (4 connections) — `server/tests/unit/realtime/test_connection_disconnection.py`
- *... and 75 more nodes in this community*

## Relationships

- [test_connection_disconnection_websockets.py](test_connection_disconnection_websockets.py.md) (14 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (12 shared connections)
- [fixture](fixture.md) (4 shared connections)
- [UUID](UUID.md) (2 shared connections)
- [DatabaseError](DatabaseError.md) (2 shared connections)
- [ConnectionManager](ConnectionManager.md) (1 shared connections)
- [connection_manager_methods.py](connection_manager_methods.py.md) (1 shared connections)

## Source Files

- `server/realtime/connection_disconnection.py`
- `server/tests/unit/realtime/test_connection_disconnection.py`

## Audit Trail

- EXTRACTED: 236 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*