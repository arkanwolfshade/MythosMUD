# test_player_disconnect_handlers.py

> 97 nodes

## Key Concepts

- **test_player_disconnect_handlers.py** (48 connections) — `server/tests/unit/realtime/test_player_disconnect_handlers.py`
- **disconnect_grace_period.py** (33 connections) — `server/realtime/disconnect_grace_period.py`
- **player_disconnect_handlers.py** (32 connections) — `server/realtime/player_disconnect_handlers.py`
- **_collect_disconnect_keys()** (19 connections) — `server/realtime/player_disconnect_handlers.py`
- **handle_player_disconnect_broadcast()** (16 connections) — `server/realtime/player_disconnect_handlers.py`
- **_cleanup_player_references()** (14 connections) — `server/realtime/player_disconnect_handlers.py`
- **age_off_disconnected_sessions()** (11 connections) — `server/realtime/player_disconnect_handlers.py`
- **flush_departing_tutorial_instance()** (11 connections) — `server/realtime/player_disconnect_handlers.py`
- **_remove_player_from_online_tracking()** (10 connections) — `server/realtime/player_disconnect_handlers.py`
- **asyncio** (10 connections)
- **InstanceFlushOwner** (9 connections) — `server/realtime/player_disconnect_handlers.py`
- **UUID** (8 connections)
- **test_flush_departing_tutorial_instance_flushes_the_players_instance()** (7 connections) — `server/tests/unit/realtime/test_player_disconnect_handlers.py`
- **_FlushOwner** (6 connections) — `server/tests/unit/realtime/test_player_disconnect_handlers.py`
- **test_flush_departing_tutorial_instance_skips_non_tutorial_players()** (6 connections) — `server/tests/unit/realtime/test_player_disconnect_handlers.py`
- **_release_container_sessions()** (5 connections) — `server/realtime/player_disconnect_handlers.py`
- **test_cleanup_player_references_releases_open_container_sessions()** (5 connections) — `server/tests/unit/realtime/test_player_disconnect_handlers.py`
- **_get_session_maps_for_age_off()** (4 connections) — `server/realtime/player_disconnect_handlers.py`
- **_purge_expired_sessions_from_maps()** (4 connections) — `server/realtime/player_disconnect_handlers.py`
- **test_handle_player_disconnect_broadcast_empty_player_name()** (4 connections) — `server/tests/unit/realtime/test_player_disconnect_handlers.py`
- **test_handle_player_disconnect_broadcast_no_persistence()** (4 connections) — `server/tests/unit/realtime/test_player_disconnect_handlers.py`
- **test_handle_player_disconnect_broadcast_no_player_name()** (4 connections) — `server/tests/unit/realtime/test_player_disconnect_handlers.py`
- **test_handle_player_disconnect_broadcast_no_room()** (4 connections) — `server/tests/unit/realtime/test_player_disconnect_handlers.py`
- **test_handle_player_disconnect_broadcast_no_room_found()** (4 connections) — `server/tests/unit/realtime/test_player_disconnect_handlers.py`
- **test_handle_player_disconnect_broadcast_room_no_player()** (4 connections) — `server/tests/unit/realtime/test_player_disconnect_handlers.py`
- *... and 72 more nodes in this community*

## Relationships

- [test_player_presence_tracker.py](test_player_presence_tracker.py.md) (14 shared connections)
- [test_rest_and_grace_period.py](test_rest_and_grace_period.py.md) (14 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (8 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (7 shared connections)
- [container_endpoints_basic.py](container_endpoints_basic.py.md) (7 shared connections)
- [InstanceFlushService](InstanceFlushService.md) (6 shared connections)
- [extract_player_name](extract_player_name.md) (5 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (3 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (3 shared connections)
- [test_look_player.py](test_look_player.py.md) (2 shared connections)
- [ContainerServiceError](ContainerServiceError.md) (2 shared connections)
- [connection_cleanup_methods.py](connection_cleanup_methods.py.md) (1 shared connections)

## Source Files

- `server/realtime/disconnect_grace_period.py`
- `server/realtime/player_disconnect_handlers.py`
- `server/tests/unit/realtime/test_player_disconnect_handlers.py`

## Audit Trail

- EXTRACTED: 235 (96%)
- INFERRED: 10 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*