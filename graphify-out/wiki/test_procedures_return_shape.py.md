# test_procedures_return_shape.py

> 19 nodes

## Key Concepts

- **test_procedures_return_shape.py** (17 connections) — `server/tests/integration/test_procedures_return_shape.py`
- **test_the_registry_part_writes_each_touch_only_their_own_columns()** (10 connections) — `server/tests/integration/test_procedures_return_shape.py`
- **AsyncSession** (7 connections)
- **test_add_player_effect_generates_id()** (6 connections) — `server/tests/integration/test_procedures_return_shape.py`
- **async_sessionmaker** (6 connections)
- **asyncio** (6 connections)
- **test_get_npc_system_statistics_return_shape()** (5 connections) — `server/tests/integration/test_procedures_return_shape.py`
- **test_get_player_by_id_return_shape_and_not_found()** (5 connections) — `server/tests/integration/test_procedures_return_shape.py`
- **test_get_rooms_with_exits_includes_arena_zone_rooms()** (5 connections) — `server/tests/integration/test_procedures_return_shape.py`
- **test_get_rooms_with_exits_return_shape()** (5 connections) — `server/tests/integration/test_procedures_return_shape.py`
- **_inventory_and_stats()** (4 connections) — `server/tests/integration/test_procedures_return_shape.py`
- **UUID** (2 connections)
- **Integration tests that call PostgreSQL procedures/functions directly and verify…** (1 connections) — `server/tests/integration/test_procedures_return_shape.py`
- **Verify get_rooms_with_exits() (room cache data source) includes arena zone…** (1 connections) — `server/tests/integration/test_procedures_return_shape.py`
- **Call get_player_by_id() with non-existent UUID; verify return shape when empty.** (1 connections) — `server/tests/integration/test_procedures_return_shape.py`
- **Call get_npc_system_statistics() and verify result columns.** (1 connections) — `server/tests/integration/test_procedures_return_shape.py`
- **update_player_inventory and update_player_row (ADR-029 step 4a), called with…** (1 connections) — `server/tests/integration/test_procedures_return_shape.py`
- **Call add_player_effect() and verify it returns a non-null UUID. This guards…** (1 connections) — `server/tests/integration/test_procedures_return_shape.py`
- **Call get_rooms_with_exits() and verify result columns match procedure…** (1 connections) — `server/tests/integration/test_procedures_return_shape.py`

## Relationships

- [PlayerAggregate](PlayerAggregate.md) (6 shared connections)
- [server/models/__init__.py](server-models-__init__.py.md) (4 shared connections)
- [PlayerQuestsPart](PlayerQuestsPart.md) (1 shared connections)
- [models/user.py](models-user.py.md) (1 shared connections)
- [NPCStartupService](NPCStartupService.md) (1 shared connections)

## Source Files

- `server/tests/integration/test_procedures_return_shape.py`

## Audit Trail

- EXTRACTED: 46 (94%)
- INFERRED: 3 (6%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*