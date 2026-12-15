# RegistryPlayerReader

> 47 nodes

## Key Concepts

- **RegistryPlayerReader** (34 connections) — `server/game/player_registry/player_reader.py`
- **persistence/test_registry_player_reader.py** (32 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- **player_reader.py** (19 connections) — `server/game/player_registry/player_reader.py`
- **_two()** (15 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- **player_from_view()** (12 connections) — `server/game/player_registry/player_reader.py`
- **asyncio** (10 connections)
- **test_a_snapshot_matches_what_the_repository_builds_from_the_same_row()** (9 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- **_nobody_else()** (7 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- **test_inside_a_unit_that_does_not_hold_the_player_the_database_read_answers()** (7 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- **_as_uuid()** (6 connections) — `server/game/player_registry/player_reader.py`
- **.by_id()** (6 connections) — `server/game/player_registry/player_reader.py`
- **.many()** (6 connections) — `server/game/player_registry/player_reader.py`
- **test_a_batch_reads_the_players_that_are_not_loaded_in_one_database_query()** (6 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- **test_a_string_id_reads_the_same_player_and_sees_its_changes()** (6 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- **test_fresh_swaps_in_the_registrys_copy_of_held_players_only_and_keeps_the_order()** (6 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- **.fresh()** (5 connections) — `server/game/player_registry/player_reader.py`
- **test_a_batch_of_loaded_players_never_touches_the_database()** (5 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- **test_a_name_looked_up_inside_a_unit_that_does_not_hold_the_player_falls_back_too()** (5 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- **test_a_name_nobody_has_is_none()** (5 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- **test_a_player_by_id_comes_from_the_registry_and_an_unknown_id_is_none()** (5 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- **test_a_player_by_name_resolves_the_name_then_reads_the_registry()** (5 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- **test_an_id_that_is_not_a_uuid_is_no_player()** (5 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- **.by_name()** (4 connections) — `server/game/player_registry/player_reader.py`
- **_as_the_database_returns_it()** (4 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- **_nobody_else_batch()** (4 connections) — `server/tests/unit/persistence/test_registry_player_reader.py`
- *... and 22 more nodes in this community*

## Relationships

- [PlayerSnapshot](PlayerSnapshot.md) (14 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (9 shared connections)
- [PlayerRepository](PlayerRepository.md) (8 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (7 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (5 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (3 shared connections)
- [test_async_persistence_registry_reads.py](test_async_persistence_registry_reads.py.md) (3 shared connections)
- [FakeDatabase](FakeDatabase.md) (3 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (2 shared connections)
- [lucidity_registry](lucidity_registry.md) (2 shared connections)
- [LucidityHarness](LucidityHarness.md) (2 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (1 shared connections)

## Source Files

- `server/game/player_registry/player_reader.py`
- `server/tests/unit/persistence/test_registry_player_reader.py`

## Audit Trail

- EXTRACTED: 129 (80%)
- INFERRED: 32 (20%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*