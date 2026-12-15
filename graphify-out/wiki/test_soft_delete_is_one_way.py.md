# test_soft_delete_is_one_way.py

> 14 nodes

## Key Concepts

- **test_soft_delete_is_one_way.py** (15 connections) — `server/tests/integration/test_soft_delete_is_one_way.py`
- **test_upsert_of_a_copy_loaded_before_the_delete_keeps_it_deleted()** (12 connections) — `server/tests/integration/test_soft_delete_is_one_way.py`
- **test_registry_write_of_an_aggregate_loaded_before_the_delete_keeps_it_deleted()** (11 connections) — `server/tests/integration/test_soft_delete_is_one_way.py`
- **_create_player()** (7 connections) — `server/tests/integration/test_soft_delete_is_one_way.py`
- **_cleanup()** (6 connections) — `server/tests/integration/test_soft_delete_is_one_way.py`
- **_is_deleted()** (6 connections) — `server/tests/integration/test_soft_delete_is_one_way.py`
- **async_sessionmaker** (5 connections)
- **AsyncSession** (5 connections)
- **UUID** (4 connections)
- **asyncio** (2 connections)
- **usefixtures** (2 connections)
- **Integration test: a full-row player write never undoes a soft delete. A copy of…** (1 connections) — `server/tests/integration/test_soft_delete_is_one_way.py`
- **upsert_player of a Player loaded before the delete leaves is_deleted and…** (1 connections) — `server/tests/integration/test_soft_delete_is_one_way.py`
- **update_player_row from a registry unit that spans the delete leaves the…** (1 connections) — `server/tests/integration/test_soft_delete_is_one_way.py`

## Relationships

- [server/models/__init__.py](server-models-__init__.py.md) (3 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (3 shared connections)
- [PlayerSavePreparer](PlayerSavePreparer.md) (3 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (2 shared connections)
- [PlayerQuestsPart](PlayerQuestsPart.md) (1 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [models/user.py](models-user.py.md) (1 shared connections)

## Source Files

- `server/tests/integration/test_soft_delete_is_one_way.py`

## Audit Trail

- EXTRACTED: 42 (91%)
- INFERRED: 4 (9%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*