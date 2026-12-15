# test_registry_amulet_lost_update.py

> 16 nodes

## Key Concepts

- **test_registry_amulet_lost_update.py** (16 connections) — `server/tests/integration/test_registry_amulet_lost_update.py`
- **test_a_tick_save_of_a_copy_loaded_before_a_pickup_keeps_the_amulet()** (12 connections) — `server/tests/integration/test_registry_amulet_lost_update.py`
- **test_save_player_still_writes_a_new_players_starting_inventory()** (11 connections) — `server/tests/integration/test_registry_amulet_lost_update.py`
- **_saved()** (7 connections) — `server/tests/integration/test_registry_amulet_lost_update.py`
- **_cleanup()** (6 connections) — `server/tests/integration/test_registry_amulet_lost_update.py`
- **_create_player()** (6 connections) — `server/tests/integration/test_registry_amulet_lost_update.py`
- **async_sessionmaker** (5 connections)
- **AsyncSession** (5 connections)
- **UUID** (4 connections)
- **_stack()** (3 connections) — `server/tests/integration/test_registry_amulet_lost_update.py`
- **asyncio** (2 connections)
- **usefixtures** (2 connections)
- **Integration test: the amulet lost update (ADR-029 step 4c-iii, the bug that…** (1 connections) — `server/tests/integration/test_registry_amulet_lost_update.py`
- **Character creation inserts through save_player, so the insert keeps writing…** (1 connections) — `server/tests/integration/test_registry_amulet_lost_update.py`
- **Both carried copies, the equipped stacks and the stats, as stored.** (1 connections) — `server/tests/integration/test_registry_amulet_lost_update.py`
- **The 15:15:23 sequence: tick load, registry pickup, tick save. The pickup and…** (1 connections) — `server/tests/integration/test_registry_amulet_lost_update.py`

## Relationships

- [server/models/__init__.py](server-models-__init__.py.md) (3 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (3 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (2 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (1 shared connections)
- [models/user.py](models-user.py.md) (1 shared connections)

## Source Files

- `server/tests/integration/test_registry_amulet_lost_update.py`

## Audit Trail

- EXTRACTED: 45 (94%)
- INFERRED: 3 (6%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*