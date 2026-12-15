# PlayerRepository

> 72 nodes

## Key Concepts

- **PlayerRepository** (40 connections) — `server/persistence/repositories/player_repository.py`
- **get_session_maker()** (21 connections) — `server/database_helpers.py`
- **row_to_player()** (20 connections) — `server/persistence/repositories/player_repository_mappers.py`
- **integration/test_registry_player_reader.py** (20 connections) — `server/tests/integration/test_registry_player_reader.py`
- **PlayerInventory** (13 connections) — `server/models/player.py`
- **test_a_list_read_shows_a_lazy_last_active_before_the_row_has_it()** (12 connections) — `server/tests/integration/test_registry_player_reader.py`
- **player_repository_mappers.py** (12 connections) — `server/persistence/repositories/player_repository_mappers.py`
- **test_a_lazy_change_is_in_the_registrys_copy_before_the_row_has_it()** (11 connections) — `server/tests/integration/test_registry_player_reader.py`
- **test_the_registrys_snapshot_equals_the_repositorys_read_of_the_same_stored_player()** (11 connections) — `server/tests/integration/test_registry_player_reader.py`
- **.validate_and_fix_player_room()** (10 connections) — `server/persistence/repositories/player_repository.py`
- **_create_player()** (9 connections) — `server/tests/integration/test_registry_player_reader.py`
- **.get_player_by_id()** (8 connections) — `server/persistence/repositories/player_repository.py`
- **.get_active_players_by_user_id()** (7 connections) — `server/persistence/repositories/player_repository.py`
- **.get_players_batch()** (7 connections) — `server/persistence/repositories/player_repository.py`
- **_cleanup()** (7 connections) — `server/tests/integration/test_registry_player_reader.py`
- **.get_player_by_name()** (6 connections) — `server/persistence/repositories/player_repository.py`
- **.get_players_by_user_id()** (6 connections) — `server/persistence/repositories/player_repository.py`
- **.get_players_in_room()** (6 connections) — `server/persistence/repositories/player_repository.py`
- **.list_players()** (6 connections) — `server/persistence/repositories/player_repository.py`
- **.save_player()** (6 connections) — `server/persistence/repositories/player_repository.py`
- **test_get_session_maker_raises_validation_error()** (6 connections) — `server/tests/unit/infrastructure/test_database_helpers.py`
- **test_get_session_maker()** (5 connections) — `server/tests/unit/infrastructure/test_database_helpers.py`
- **Any** (5 connections)
- **UUID** (5 connections)
- **async_sessionmaker** (5 connections)
- *... and 47 more nodes in this community*

## Relationships

- [PlayerSnapshot](PlayerSnapshot.md) (15 shared connections)
- [log_and_raise](log_and_raise.md) (9 shared connections)
- [PlayerInventory](PlayerInventory.md) (8 shared connections)
- [RegistryPlayerReader](RegistryPlayerReader.md) (8 shared connections)
- [server/models/__init__.py](server-models-__init__.py.md) (7 shared connections)
- [test_player_repository.py](test_player_repository.py.md) (7 shared connections)
- [test_database_helpers.py](test_database_helpers.py.md) (6 shared connections)
- [test_player_repository_candidates.py](test_player_repository_candidates.py.md) (5 shared connections)
- [FakeDatabase](FakeDatabase.md) (4 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (4 shared connections)
- [DatabaseManager](DatabaseManager.md) (4 shared connections)
- [test_player_effect_repository.py](test_player_effect_repository.py.md) (2 shared connections)

## Source Files

- `server/database_helpers.py`
- `server/models/player.py`
- `server/persistence/repositories/player_effect_repository.py`
- `server/persistence/repositories/player_repository.py`
- `server/persistence/repositories/player_repository_mappers.py`
- `server/tests/integration/test_registry_player_reader.py`
- `server/tests/unit/infrastructure/test_database_helpers.py`

## Audit Trail

- EXTRACTED: 190 (86%)
- INFERRED: 32 (14%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*