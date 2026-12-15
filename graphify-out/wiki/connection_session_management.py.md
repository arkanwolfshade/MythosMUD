# connection_session_management.py

> 19 nodes

## Key Concepts

- **connection_session_management.py** (26 connections) — `server/realtime/connection_session_management.py`
- **_SessionConnectionManager** (15 connections) — `server/realtime/connection_session_management.py`
- **handle_new_game_session_impl()** (11 connections) — `server/realtime/connection_session_management.py`
- **_disconnect_all_connections_for_session()** (10 connections) — `server/realtime/connection_session_management.py`
- **_cleanup_old_session_tracking()** (9 connections) — `server/realtime/connection_session_management.py`
- **_migrate_player_to_new_session()** (9 connections) — `server/realtime/connection_session_management.py`
- **_cleanup_player_data_for_session()** (8 connections) — `server/realtime/connection_session_management.py`
- **UUID** (7 connections)
- **NewGameSessionResult** (5 connections) — `server/realtime/connection_session_management.py`
- **Protocol** (1 connections)
- **TypedDict** (1 connections)
- **Connection session management for connection manager. This module handles…** (1 connections) — `server/realtime/connection_session_management.py`
- **Disconnect all connections for a new game session. Args: connection_ids: List…** (1 connections) — `server/realtime/connection_session_management.py`
- **Clean up old session tracking on reconnect. When a player reconnects, purge…** (1 connections) — `server/realtime/connection_session_management.py`
- **Clean up player data for a new session. Args: player_id: The player's ID…** (1 connections) — `server/realtime/connection_session_management.py`
- **Disconnect the player's existing connections and rebind session tracking to the…** (1 connections) — `server/realtime/connection_session_management.py`
- **Handle a new game session by disconnecting existing connections. Args:…** (1 connections) — `server/realtime/connection_session_management.py`
- **Result payload from handle_new_game_session_impl.** (1 connections) — `server/realtime/connection_session_management.py`
- **Connection manager surface used by session-replacement helpers.** (1 connections) — `server/realtime/connection_session_management.py`

## Relationships

- [test_connection_session_management.py](test_connection_session_management.py.md) (24 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (9 shared connections)
- [ConnectionMetadata](ConnectionMetadata.md) (2 shared connections)
- [RateLimiter](RateLimiter.md) (2 shared connections)
- [MessageQueue](MessageQueue.md) (2 shared connections)
- [DatabaseError](DatabaseError.md) (2 shared connections)
- [test_connection_establishment.py](test_connection_establishment.py.md) (1 shared connections)

## Source Files

- `server/realtime/connection_session_management.py`

## Audit Trail

- EXTRACTED: 72 (95%)
- INFERRED: 4 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*