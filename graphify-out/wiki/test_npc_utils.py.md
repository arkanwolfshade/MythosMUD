# test_npc_utils.py

> 121 nodes

## Key Concepts

- **test_npc_utils.py** (37 connections) — `server/tests/unit/npc/test_npc_utils.py`
- **test_lifecycle_respawn.py** (22 connections) — `server/tests/unit/npc/test_lifecycle_respawn.py`
- **extract_room_id_from_npc()** (15 connections) — `server/npc/npc_utils.py`
- **_make_manager()** (14 connections) — `server/tests/unit/npc/test_lifecycle_respawn.py`
- **npc_utils.py** (14 connections) — `server/npc/npc_utils.py`
- **process_respawn_queue_impl()** (13 connections) — `server/npc/lifecycle_respawn.py`
- **_respawn_data()** (13 connections) — `server/tests/unit/npc/test_lifecycle_respawn.py`
- **extract_definition_id_from_npc()** (12 connections) — `server/npc/npc_utils.py`
- **extract_npc_metadata()** (12 connections) — `server/npc/npc_utils.py`
- **lifecycle_respawn.py** (12 connections) — `server/npc/lifecycle_respawn.py`
- **_attempt_respawn_impl()** (11 connections) — `server/npc/lifecycle_respawn.py`
- **spawn_npc_via_population_controller()** (11 connections) — `server/npc/npc_utils.py`
- **_process_respawn_queue_entry()** (8 connections) — `server/npc/lifecycle_respawn.py`
- **extract_room_id_from_lifecycle_record()** (8 connections) — `server/npc/npc_utils.py`
- **.despawn_npc()** (8 connections) — `server/npc/population_control.py`
- **_resolve_despawn_room_id()** (6 connections) — `server/npc/lifecycle_despawn.py`
- **_cleanup_respawn_queue()** (6 connections) — `server/npc/lifecycle_respawn.py`
- **._get_active_npcs_from_lifecycle_manager()** (6 connections) — `server/npc/population_control.py`
- **Any** (6 connections)
- **.cleanup_inactive_npcs()** (5 connections) — `server/npc/population_control.py`
- **._should_remove_inactive_npc()** (5 connections) — `server/npc/population_control.py`
- **test_attempt_respawn_routes_through_population_controller()** (5 connections) — `server/tests/unit/npc/test_lifecycle_respawn.py`
- **.is_required()** (4 connections) — `server/models/npc.py`
- **_room_id_from_lifecycle_event()** (4 connections) — `server/npc/npc_utils.py`
- **test_attempt_respawn_can_spawn_false()** (4 connections) — `server/tests/unit/npc/test_lifecycle_respawn.py`
- *... and 96 more nodes in this community*

## Relationships

- [event_types.py](event_types.py.md) (22 shared connections)
- [NPCLifecycleManager](NPCLifecycleManager.md) (9 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (4 shared connections)
- [test_lifecycle_periodic.py](test_lifecycle_periodic.py.md) (3 shared connections)
- [NPCBase](NPCBase.md) (2 shared connections)
- [NPCSpawnRule](NPCSpawnRule.md) (1 shared connections)

## Source Files

- `server/models/npc.py`
- `server/npc/lifecycle_despawn.py`
- `server/npc/lifecycle_manager.py`
- `server/npc/lifecycle_respawn.py`
- `server/npc/npc_utils.py`
- `server/npc/population_control.py`
- `server/tests/unit/npc/test_lifecycle_respawn.py`
- `server/tests/unit/npc/test_npc_utils.py`

## Audit Trail

- EXTRACTED: 245 (99%)
- INFERRED: 3 (1%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*