# asyncio

> 14 nodes

## Key Concepts

- **asyncio** (35 connections)
- **test_get_npc_definitions_by_type()** (5 connections) — `server/tests/unit/services/test_npc_service.py`
- **test_delete_npc_definition_not_found()** (4 connections) — `server/tests/unit/services/test_npc_service.py`
- **test_get_npc_definitions_database_error()** (4 connections) — `server/tests/unit/services/test_npc_service.py`
- **test_get_npc_definitions_empty()** (4 connections) — `server/tests/unit/services/test_npc_service.py`
- **test_create_npc_definition_invalid_max_population()** (3 connections) — `server/tests/unit/services/test_npc_service.py`
- **test_create_npc_definition_invalid_type()** (3 connections) — `server/tests/unit/services/test_npc_service.py`
- **test_get_npc_definition_error()** (3 connections) — `server/tests/unit/services/test_npc_service.py`
- **Test create_npc_definition() raises ValueError for invalid type.** (2 connections) — `server/tests/unit/services/test_npc_service.py`
- **Test get_npc_definitions() returns empty list when no definitions.** (1 connections) — `server/tests/unit/services/test_npc_service.py`
- **Test get_npc_definitions() handles database errors.** (1 connections) — `server/tests/unit/services/test_npc_service.py`
- **Test get_npc_definition() handles errors.** (1 connections) — `server/tests/unit/services/test_npc_service.py`
- **Test delete_npc_definition() returns False when not found.** (1 connections) — `server/tests/unit/services/test_npc_service.py`
- **Test get_npc_definitions_by_type() filters by type.** (1 connections) — `server/tests/unit/services/test_npc_service.py`

## Relationships

- [test_npc_service.py](test_npc_service.py.md) (12 shared connections)
- [_mock_result_mappings_all](_mock_result_mappings_all.md) (10 shared connections)
- [_def_row](_def_row.md) (8 shared connections)
- [_spawn_rule_row](_spawn_rule_row.md) (5 shared connections)
- [DatabaseError](DatabaseError.md) (1 shared connections)
- [test_create_npc_definition_success](test_create_npc_definition_success.md) (1 shared connections)
- [test_get_npc_definitions_success](test_get_npc_definitions_success.md) (1 shared connections)
- [NPCService](NPCService.md) (1 shared connections)
- [test_update_npc_definition_invalid_type](test_update_npc_definition_invalid_type.md) (1 shared connections)

## Source Files

- `server/tests/unit/services/test_npc_service.py`

## Audit Trail

- EXTRACTED: 53 (98%)
- INFERRED: 1 (2%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*