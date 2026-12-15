# test_player_presence_tracker.py

> 162 nodes

## Key Concepts

- **test_player_presence_tracker.py** (79 connections) — `server/tests/unit/realtime/test_player_presence_tracker.py`
- **player_presence_tracker.py** (63 connections) — `server/realtime/player_presence_tracker.py`
- **track_player_disconnected_impl()** (32 connections) — `server/realtime/player_presence_tracker.py`
- **asyncio** (27 connections)
- **track_player_connected_impl()** (22 connections) — `server/realtime/player_presence_tracker.py`
- **_resolve_room_id_for_tutorial_reconnect()** (18 connections) — `server/realtime/player_presence_tracker.py`
- **test_tutorial_reentry_gives_stranded_player_a_fresh_instance()** (14 connections) — `server/tests/unit/realtime/test_player_presence_tracker.py`
- **test_lost_instance_is_replaced_populated_and_its_leftovers_are_cleared()** (13 connections) — `server/tests/unit/realtime/test_player_presence_tracker.py`
- **_start_fresh_instance()** (11 connections) — `server/realtime/player_presence_tracker.py`
- **_build_player_info()** (10 connections) — `server/realtime/player_presence_tracker.py`
- **_manager_with()** (10 connections) — `server/tests/unit/realtime/test_player_presence_tracker.py`
- **test_new_character_gets_a_populated_instance_and_keeps_their_belongings()** (10 connections) — `server/tests/unit/realtime/test_player_presence_tracker.py`
- **Any** (10 connections)
- **UUID** (10 connections)
- **_acquire_disconnect_lock()** (9 connections) — `server/realtime/player_presence_tracker.py`
- **broadcast_connection_message_impl()** (9 connections) — `server/realtime/player_presence_tracker.py`
- **_resolve_room_id()** (9 connections) — `server/realtime/player_presence_tracker.py`
- **_should_skip_disconnect()** (9 connections) — `server/realtime/player_presence_tracker.py`
- **_warm_corruption_tier_cache()** (9 connections) — `server/realtime/player_presence_tracker.py`
- **test_live_instance_keeps_the_players_room_when_it_is_inside_it()** (9 connections) — `server/tests/unit/realtime/test_player_presence_tracker.py`
- **test_tutorial_reentry_ignores_players_outside_templates()** (9 connections) — `server/tests/unit/realtime/test_player_presence_tracker.py`
- **_two_room_tutorial()** (9 connections) — `server/tests/unit/realtime/test_player_presence_tracker.py`
- **QuestResetter** (8 connections) — `server/game/instance_state.py`
- **_tutorial_instance_services()** (8 connections) — `server/realtime/player_presence_tracker.py`
- **InstanceManager** (8 connections)
- *... and 137 more nodes in this community*

## Relationships

- [PlayerSnapshot](PlayerSnapshot.md) (14 shared connections)
- [test_player_disconnect_handlers.py](test_player_disconnect_handlers.py.md) (14 shared connections)
- [FakeDatabase](FakeDatabase.md) (10 shared connections)
- [CorruptionTier](CorruptionTier.md) (9 shared connections)
- [test_container_transfers.py](test_container_transfers.py.md) (8 shared connections)
- [DatabaseError](DatabaseError.md) (7 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (6 shared connections)
- [extract_player_name](extract_player_name.md) (6 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (6 shared connections)
- [test_rest_and_grace_period.py](test_rest_and_grace_period.py.md) (5 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (5 shared connections)
- [test_rest_command.py](test_rest_command.py.md) (4 shared connections)

## Source Files

- `server/game/instance_state.py`
- `server/realtime/player_presence_tracker.py`
- `server/tests/unit/realtime/test_player_presence_tracker.py`
- `server/tests/unit/realtime/test_player_presence_tracker_grace_period.py`

## Audit Trail

- EXTRACTED: 423 (96%)
- INFERRED: 19 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*