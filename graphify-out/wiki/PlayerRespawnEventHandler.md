# PlayerRespawnEventHandler

> 50 nodes

## Key Concepts

- **PlayerRespawnEventHandler** (57 connections) — `server/realtime/player_event_handlers_respawn.py`
- **player_event_handlers_respawn.py** (25 connections) — `server/realtime/player_event_handlers_respawn.py`
- **RespawnPlayerEventPayload** (13 connections) — `server/realtime/player_event_handlers_respawn_types.py`
- **.handle_player_delirium_respawned()** (9 connections) — `server/realtime/player_event_handlers_respawn.py`
- **.handle_player_respawned()** (9 connections) — `server/realtime/player_event_handlers_respawn.py`
- **._resolve_player_data_for_respawn_event()** (8 connections) — `server/realtime/player_event_handlers_respawn.py`
- **._fetch_delirium_respawn_player_snapshot()** (7 connections) — `server/realtime/player_event_handlers_respawn.py`
- **._fetch_fallback_player_data_for_respawn()** (7 connections) — `server/realtime/player_event_handlers_respawn.py`
- **.get_player_data_for_respawn()** (7 connections) — `server/realtime/player_event_handlers_respawn.py`
- **UUID** (7 connections)
- **._build_player_respawned_event()** (6 connections) — `server/realtime/player_event_handlers_respawn.py`
- **._build_respawn_player_payload()** (6 connections) — `server/realtime/player_event_handlers_respawn.py`
- **.send_respawn_event_with_retry()** (6 connections) — `server/realtime/player_event_handlers_respawn.py`
- **RespawnPlayerStatsPayload** (5 connections) — `server/realtime/player_event_handlers_respawn_types.py`
- **._build_fallback_respawn_player_payload()** (5 connections) — `server/realtime/player_event_handlers_respawn.py`
- **._emit_respawn_room_posture()** (5 connections) — `server/realtime/player_event_handlers_respawn.py`
- **.get_player_data_for_delirium_respawn()** (5 connections) — `server/realtime/player_event_handlers_respawn.py`
- **._prepare_room_data_for_respawn()** (5 connections) — `server/realtime/player_event_handlers_respawn.py`
- **._send_room_occupants_after_respawn()** (5 connections) — `server/realtime/player_event_handlers_respawn.py`
- **PlayerRespawnedEvent** (5 connections)
- **.get_current_lucidity()** (4 connections) — `server/realtime/player_event_handlers_respawn.py`
- **._position_from_stats()** (4 connections) — `server/realtime/player_event_handlers_respawn.py`
- **.update_connection_manager_position()** (4 connections) — `server/realtime/player_event_handlers_respawn.py`
- **._room_data_from_persistence_room()** (3 connections) — `server/realtime/player_event_handlers_respawn.py`
- **NpcOccupant** (3 connections)
- *... and 25 more nodes in this community*

## Relationships

- [test_player_event_handlers_respawn.py](test_player_event_handlers_respawn.py.md) (29 shared connections)
- [player_event_handlers.py](player_event_handlers.py.md) (4 shared connections)
- [test_message_category_invariants.py](test_message_category_invariants.py.md) (4 shared connections)
- [player_event_handlers_respawn_room.py](player_event_handlers_respawn_room.py.md) (4 shared connections)
- [player_event_handlers_state.py](player_event_handlers_state.py.md) (3 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (2 shared connections)
- [PlayerRespawnService](PlayerRespawnService.md) (2 shared connections)
- [event_types.py](event_types.py.md) (2 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (1 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [.state](state.md) (1 shared connections)

## Source Files

- `server/realtime/__init__.py`
- `server/realtime/player_event_handlers_respawn.py`
- `server/realtime/player_event_handlers_respawn_types.py`

## Audit Trail

- EXTRACTED: 125 (82%)
- INFERRED: 28 (18%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*