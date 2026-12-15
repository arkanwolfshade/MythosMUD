# PlayerSavePreparer

> 41 nodes

## Key Concepts

- **PlayerSavePreparer** (22 connections) — `server/persistence/repositories/player_repository_save.py`
- **test_dp_round_trip.py** (22 connections) — `server/tests/integration/test_dp_round_trip.py`
- **test_a_stale_full_row_save_keeps_the_stored_dp_and_death_room()** (15 connections) — `server/tests/integration/test_dp_round_trip.py`
- **player_repository_save.py** (13 connections) — `server/persistence/repositories/player_repository_save.py`
- **test_death_and_respawn_round_trip()** (11 connections) — `server/tests/integration/test_dp_round_trip.py`
- **.prepare()** (8 connections) — `server/persistence/repositories/player_repository_save.py`
- **_registry()** (7 connections) — `server/tests/integration/test_dp_round_trip.py`
- **._prepare_inventory_payload()** (6 connections) — `server/persistence/repositories/player_repository_save.py`
- **cleanup_test_user()** (6 connections) — `server/tests/integration/test_dp_round_trip.py`
- **_row()** (6 connections) — `server/tests/integration/test_dp_round_trip.py`
- **_set_room()** (6 connections) — `server/tests/integration/test_dp_round_trip.py`
- **async_sessionmaker** (6 connections)
- **AsyncSession** (6 connections)
- **._normalize_timestamps()** (5 connections) — `server/persistence/repositories/player_repository_save.py`
- **UUID** (5 connections)
- **_parse_equipped_raw()** (4 connections) — `server/persistence/repositories/player_repository_save.py`
- **_parse_inventory_raw()** (4 connections) — `server/persistence/repositories/player_repository_save.py`
- **._normalize_is_admin()** (4 connections) — `server/persistence/repositories/player_repository_save.py`
- **._upsert_numeric_defaults()** (4 connections) — `server/persistence/repositories/player_repository_save.py`
- **._upsert_string_defaults()** (4 connections) — `server/persistence/repositories/player_repository_save.py`
- **Any** (4 connections)
- **.execute()** (3 connections) — `server/persistence/repositories/player_repository_save.py`
- **.__init__()** (2 connections) — `server/persistence/repositories/player_repository_save.py`
- **datetime** (2 connections)
- **asyncio** (2 connections)
- *... and 16 more nodes in this community*

## Relationships

- [create_test_player](create_test_player.md) (9 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (8 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (6 shared connections)
- [test_corruption_round_trip.py](test_corruption_round_trip.py.md) (3 shared connections)
- [test_soft_delete_is_one_way.py](test_soft_delete_is_one_way.py.md) (3 shared connections)
- [PlayerRespawnService](PlayerRespawnService.md) (3 shared connections)
- [PlayerRepository](PlayerRepository.md) (2 shared connections)
- [log_and_raise](log_and_raise.md) (2 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (2 shared connections)
- [FakeDatabase](FakeDatabase.md) (2 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (2 shared connections)
- [PlayerQuestsPart](PlayerQuestsPart.md) (1 shared connections)

## Source Files

- `server/persistence/repositories/player_repository_save.py`
- `server/tests/integration/test_dp_round_trip.py`

## Audit Trail

- EXTRACTED: 108 (91%)
- INFERRED: 11 (9%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*