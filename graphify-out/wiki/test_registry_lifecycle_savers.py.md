# test_registry_lifecycle_savers.py

> 15 nodes

## Key Concepts

- **test_registry_lifecycle_savers.py** (18 connections) — `server/tests/integration/test_registry_lifecycle_savers.py`
- **test_tutorial_placement_commits_the_room_and_the_instance()** (10 connections) — `server/tests/integration/test_registry_lifecycle_savers.py`
- **test_last_active_is_stamped_lazily_and_the_sweep_writes_it()** (9 connections) — `server/tests/integration/test_registry_lifecycle_savers.py`
- **_registry()** (8 connections) — `server/tests/integration/test_registry_lifecycle_savers.py`
- **_create_player()** (7 connections) — `server/tests/integration/test_registry_lifecycle_savers.py`
- **_cleanup()** (6 connections) — `server/tests/integration/test_registry_lifecycle_savers.py`
- **_stored_last_active()** (6 connections) — `server/tests/integration/test_registry_lifecycle_savers.py`
- **async_sessionmaker** (6 connections)
- **AsyncSession** (6 connections)
- **UUID** (4 connections)
- **asyncio** (2 connections)
- **datetime** (2 connections)
- **usefixtures** (2 connections)
- **Integration tests: the connection-lifecycle savers write through the registry…** (1 connections) — `server/tests/integration/test_registry_lifecycle_savers.py`
- **No idle TTL, so every read loads the player fresh from the database.** (1 connections) — `server/tests/integration/test_registry_lifecycle_savers.py`

## Relationships

- [FakeDatabase](FakeDatabase.md) (4 shared connections)
- [server/models/__init__.py](server-models-__init__.py.md) (3 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (2 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (2 shared connections)
- [test_container_transfers.py](test_container_transfers.py.md) (1 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (1 shared connections)
- [models/user.py](models-user.py.md) (1 shared connections)

## Source Files

- `server/tests/integration/test_registry_lifecycle_savers.py`

## Audit Trail

- EXTRACTED: 50 (98%)
- INFERRED: 1 (2%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*