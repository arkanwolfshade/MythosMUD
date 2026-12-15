# test_real_time_helpers.py

> 62 nodes

## Key Concepts

- **test_real_time_helpers.py** (40 connections) — `server/tests/unit/api/test_real_time_helpers.py`
- **asyncio** (20 connections)
- **realtime/realtime.py** (14 connections) — `server/schemas/realtime/realtime.py`
- **handle_new_game_session()** (11 connections) — `server/api/real_time.py`
- **ConnectionStatisticsResponse** (8 connections) — `server/schemas/realtime/realtime.py`
- **ErrorStatistics** (7 connections) — `server/schemas/realtime/presence_data.py`
- **PresenceStatistics** (7 connections) — `server/schemas/realtime/presence_data.py`
- **SessionStatistics** (7 connections) — `server/schemas/realtime/presence_data.py`
- **presence_data.py** (7 connections) — `server/schemas/realtime/presence_data.py`
- **test_get_connection_statistics()** (6 connections) — `server/tests/unit/api/test_real_time_helpers.py`
- **BaseModel** (6 connections)
- **NewGameSessionResponse** (5 connections) — `server/schemas/realtime/realtime.py`
- **PlayerConnectionsResponse** (5 connections) — `server/schemas/realtime/realtime.py`
- **resolve_connection_manager()** (5 connections) — `server/api/real_time.py`
- **test_resolve_player_id_query_rejected_when_fallback_off()** (5 connections) — `server/tests/unit/api/test_real_time_helpers.py`
- **SessionInfo** (4 connections) — `server/schemas/realtime/realtime.py`
- **test_ensure_connection_manager_missing()** (4 connections) — `server/tests/unit/api/test_real_time_helpers.py`
- **test_handle_new_game_session_invalid_json()** (4 connections) — `server/tests/unit/api/test_real_time_helpers.py`
- **test_handle_new_game_session_missing_session_id()** (4 connections) — `server/tests/unit/api/test_real_time_helpers.py`
- **test_parse_websocket_token_header_parse_error()** (4 connections) — `server/tests/unit/api/test_real_time_helpers.py`
- **test_resolve_player_id_from_token_no_player()** (4 connections) — `server/tests/unit/api/test_real_time_helpers.py`
- **test_resolve_player_id_missing_token_and_player_id()** (4 connections) — `server/tests/unit/api/test_real_time_helpers.py`
- **test_resolve_player_id_query_allowed_when_fallback_on()** (4 connections) — `server/tests/unit/api/test_real_time_helpers.py`
- **HealthInfo** (3 connections) — `server/schemas/realtime/realtime.py`
- **PresenceInfo** (3 connections) — `server/schemas/realtime/realtime.py`
- *... and 37 more nodes in this community*

## Relationships

- [real_time.py](real_time.py.md) (28 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (9 shared connections)
- [test_message_handlers.py](test_message_handlers.py.md) (5 shared connections)
- [models/user.py](models-user.py.md) (3 shared connections)
- [AttributeError](AttributeError.md) (1 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [DatabaseError](DatabaseError.md) (1 shared connections)

## Source Files

- `server/api/real_time.py`
- `server/schemas/realtime/presence_data.py`
- `server/schemas/realtime/realtime.py`
- `server/tests/unit/api/test_real_time_helpers.py`

## Audit Trail

- EXTRACTED: 140 (91%)
- INFERRED: 14 (9%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*