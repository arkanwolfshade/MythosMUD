# test_registry_stat_writers.py

> 25 nodes

## Key Concepts

- **test_registry_stat_writers.py** (15 connections) — `server/tests/integration/test_registry_stat_writers.py`
- **test_a_save_of_a_copy_loaded_before_the_change_keeps_it()** (12 connections) — `server/tests/integration/test_registry_stat_writers.py`
- **make_stat_adjuster()** (11 connections) — `server/container/bundles/combat.py`
- **_registry()** (10 connections) — `server/tests/integration/test_registry_stat_writers.py`
- **test_a_save_of_a_stale_copy_keeps_every_registry_owned_row_value()** (9 connections) — `server/tests/integration/test_registry_stat_writers.py`
- **_stat()** (8 connections) — `server/tests/integration/test_registry_stat_writers.py`
- **test_a_single_stat_unit_writes_only_its_key()** (8 connections) — `server/tests/integration/test_registry_stat_writers.py`
- **test_fear_and_occult_knowledge_add_up_in_the_database()** (8 connections) — `server/tests/integration/test_registry_stat_writers.py`
- **async_sessionmaker** (7 connections)
- **AsyncSession** (7 connections)
- **UUID** (6 connections)
- **player_row()** (5 connections) — `server/tests/integration/test_registry_stat_writers.py`
- **asyncio** (4 connections)
- **usefixtures** (2 connections)
- **StatAdjuster** (1 connections)
- **fixture** (1 connections)
- **parametrize** (1 connections)
- **Add to one numeric stats key (fear, occult knowledge) as a synchronous player…** (1 connections) — `server/container/bundles/combat.py`
- **Integration tests: fear, occult knowledge, admin-set stats and the players row…** (1 connections) — `server/tests/integration/test_registry_stat_writers.py`
- **Step 8c-ii: upsert_player no longer writes room, respawn room, admin,…** (1 connections) — `server/tests/integration/test_registry_stat_writers.py`
- **Create a user and a player row with the schema's default stats. Yields…** (1 connections) — `server/tests/integration/test_registry_stat_writers.py`
- **One ``stats`` key as stored, or None.** (1 connections) — `server/tests/integration/test_registry_stat_writers.py`
- **No idle TTL, so every unit loads the player fresh from the database.** (1 connections) — `server/tests/integration/test_registry_stat_writers.py`
- **What admin set stat now does for a generic stat: one ``stats`` key, merged,…** (1 connections) — `server/tests/integration/test_registry_stat_writers.py`
- **upsert_player used to write the loaded copy's value back: now only the registry…** (1 connections) — `server/tests/integration/test_registry_stat_writers.py`

## Relationships

- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (6 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (3 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (3 shared connections)
- [FakeDatabase](FakeDatabase.md) (2 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (1 shared connections)

## Source Files

- `server/container/bundles/combat.py`
- `server/tests/integration/test_registry_stat_writers.py`

## Audit Trail

- EXTRACTED: 67 (97%)
- INFERRED: 2 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*