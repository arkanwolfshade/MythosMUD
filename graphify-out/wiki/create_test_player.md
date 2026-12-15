# create_test_player

> 54 nodes

## Key Concepts

- **create_test_player()** (21 connections) — `server/tests/fixtures/integration/players.py`
- **test_mp_round_trip.py** (19 connections) — `server/tests/integration/test_mp_round_trip.py`
- **delete_test_user()** (16 connections) — `server/tests/fixtures/integration/players.py`
- **test_a_stale_full_row_save_keeps_the_stored_mp()** (14 connections) — `server/tests/integration/test_mp_round_trip.py`
- **test_lucidity_round_trip.py** (14 connections) — `server/tests/integration/test_lucidity_round_trip.py`
- **integration/players.py** (12 connections) — `server/tests/fixtures/integration/players.py`
- **test_lucidity_adjustment_round_trip()** (11 connections) — `server/tests/integration/test_lucidity_round_trip.py`
- **test_a_drain_moves_mp_between_two_players()** (11 connections) — `server/tests/integration/test_mp_round_trip.py`
- **integration/test_player_spell_repository.py** (10 connections) — `server/tests/integration/test_player_spell_repository.py`
- **test_mp_round_trip()** (9 connections) — `server/tests/integration/test_mp_round_trip.py`
- **_registry()** (8 connections) — `server/tests/integration/test_mp_round_trip.py`
- **test_cooldowns_and_exposure_round_trip()** (7 connections) — `server/tests/integration/test_lucidity_round_trip.py`
- **_stats()** (7 connections) — `server/tests/integration/test_mp_round_trip.py`
- **player_id()** (7 connections) — `server/tests/integration/test_player_spell_repository.py`
- **cleanup_test_user()** (6 connections) — `server/tests/integration/test_lucidity_round_trip.py`
- **cleanup_test_user()** (6 connections) — `server/tests/integration/test_mp_round_trip.py`
- **async_sessionmaker** (6 connections)
- **AsyncSession** (6 connections)
- **_ledger()** (5 connections) — `server/tests/integration/test_lucidity_round_trip.py`
- **_stored()** (5 connections) — `server/tests/integration/test_lucidity_round_trip.py`
- **spell_id()** (5 connections) — `server/tests/integration/test_player_spell_repository.py`
- **async_sessionmaker** (5 connections)
- **AsyncSession** (5 connections)
- **UUID** (5 connections)
- **UUID** (5 connections)
- *... and 29 more nodes in this community*

## Relationships

- [PlayerSavePreparer](PlayerSavePreparer.md) (9 shared connections)
- [test_corruption_round_trip.py](test_corruption_round_trip.py.md) (6 shared connections)
- [PlayerMpService](PlayerMpService.md) (5 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (4 shared connections)
- [FakeDatabase](FakeDatabase.md) (4 shared connections)
- [server/models/__init__.py](server-models-__init__.py.md) (3 shared connections)
- [LucidityService](LucidityService.md) (3 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (2 shared connections)
- [PlayerQuestsPart](PlayerQuestsPart.md) (1 shared connections)
- [models/user.py](models-user.py.md) (1 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [log_and_raise](log_and_raise.md) (1 shared connections)

## Source Files

- `server/tests/fixtures/integration/players.py`
- `server/tests/integration/test_lucidity_round_trip.py`
- `server/tests/integration/test_mp_round_trip.py`
- `server/tests/integration/test_player_spell_repository.py`

## Audit Trail

- EXTRACTED: 150 (96%)
- INFERRED: 7 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*