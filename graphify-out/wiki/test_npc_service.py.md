# test_npc_service.py

> 12 nodes

## Key Concepts

- **test_npc_service.py** (49 connections) — `server/tests/unit/services/test_npc_service.py`
- **test_create_npc_definition_with_base_stats()** (5 connections) — `server/tests/unit/services/test_npc_service.py`
- **test_get_spawn_rules_database_error()** (4 connections) — `server/tests/unit/services/test_npc_service.py`
- **test_get_system_statistics_database_error()** (4 connections) — `server/tests/unit/services/test_npc_service.py`
- **test_get_system_statistics_success()** (4 connections) — `server/tests/unit/services/test_npc_service.py`
- **test_create_npc_definition_invalid_probability()** (3 connections) — `server/tests/unit/services/test_npc_service.py`
- **Unit tests for NPC service. Tests the NPCService class.** (1 connections) — `server/tests/unit/services/test_npc_service.py`
- **Test create_npc_definition() raises ValueError for invalid probability.** (1 connections) — `server/tests/unit/services/test_npc_service.py`
- **Test create_npc_definition() handles base_stats.** (1 connections) — `server/tests/unit/services/test_npc_service.py`
- **Test get_spawn_rules() handles database errors.** (1 connections) — `server/tests/unit/services/test_npc_service.py`
- **Test get_system_statistics() successfully generates stats.** (1 connections) — `server/tests/unit/services/test_npc_service.py`
- **Test get_system_statistics() handles database errors.** (1 connections) — `server/tests/unit/services/test_npc_service.py`

## Relationships

- [asyncio](asyncio.md) (12 shared connections)
- [_mock_result_mappings_all](_mock_result_mappings_all.md) (10 shared connections)
- [_def_row](_def_row.md) (9 shared connections)
- [NPCService](NPCService.md) (6 shared connections)
- [_spawn_rule_row](_spawn_rule_row.md) (6 shared connections)
- [DatabaseError](DatabaseError.md) (4 shared connections)
- [NPCSpawnRule](NPCSpawnRule.md) (1 shared connections)
- [ZoneConfiguration](ZoneConfiguration.md) (1 shared connections)
- [event_types.py](event_types.py.md) (1 shared connections)
- [test_get_npc_definitions_success](test_get_npc_definitions_success.md) (1 shared connections)
- [test_create_npc_definition_success](test_create_npc_definition_success.md) (1 shared connections)
- [test_update_npc_definition_invalid_type](test_update_npc_definition_invalid_type.md) (1 shared connections)

## Source Files

- `server/tests/unit/services/test_npc_service.py`

## Audit Trail

- EXTRACTED: 62 (97%)
- INFERRED: 2 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*