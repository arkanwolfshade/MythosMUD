# Any

> 17 nodes

## Key Concepts

- **Any** (10 connections)
- **_update_delivery_status()** (8 connections) — `server/realtime/connection_helpers.py`
- **broadcast_global_event_impl()** (6 connections) — `server/realtime/connection_helpers.py`
- **mark_player_seen_impl()** (5 connections) — `server/realtime/connection_helpers.py`
- **test_broadcast_global_event_impl()** (4 connections) — `server/tests/unit/realtime/test_connection_helpers_impl.py`
- **test_mark_player_seen_impl()** (3 connections) — `server/tests/unit/realtime/test_connection_helpers_impl.py`
- **test_update_delivery_status_failed()** (3 connections) — `server/tests/unit/realtime/test_connection_helpers_impl.py`
- **test_update_delivery_status_no_attempts()** (3 connections) — `server/tests/unit/realtime/test_connection_helpers_impl.py`
- **test_update_delivery_status_success()** (3 connections) — `server/tests/unit/realtime/test_connection_helpers_impl.py`
- **Update final delivery status based on connection results. Args:…** (1 connections) — `server/realtime/connection_helpers.py`
- **Broadcast a global event to all connected players.** (1 connections) — `server/realtime/connection_helpers.py`
- **Update last-seen timestamp for a player and all their connections.** (1 connections) — `server/realtime/connection_helpers.py`
- **Test broadcast_global_event_impl() broadcasts global event.** (1 connections) — `server/tests/unit/realtime/test_connection_helpers_impl.py`
- **Test mark_player_seen_impl() marks player as seen.** (1 connections) — `server/tests/unit/realtime/test_connection_helpers_impl.py`
- **Test _update_delivery_status() when no connection attempts.** (1 connections) — `server/tests/unit/realtime/test_connection_helpers_impl.py`
- **Test _update_delivery_status() updates status for success.** (1 connections) — `server/tests/unit/realtime/test_connection_helpers_impl.py`
- **Test _update_delivery_status() updates status for failure.** (1 connections) — `server/tests/unit/realtime/test_connection_helpers_impl.py`

## Relationships

- [test_connection_helpers_impl.py](test_connection_helpers_impl.py.md) (13 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (4 shared connections)
- [AttributeError](AttributeError.md) (1 shared connections)
- [broadcast_room_event_impl](broadcast_room_event_impl.md) (1 shared connections)
- [_optimize_payload](_optimize_payload.md) (1 shared connections)
- [convert_uuids_to_strings](convert_uuids_to_strings.md) (1 shared connections)

## Source Files

- `server/realtime/connection_helpers.py`
- `server/tests/unit/realtime/test_connection_helpers_impl.py`

## Audit Trail

- EXTRACTED: 37 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*