# test_corruption_round_trip.py

> 18 nodes

## Key Concepts

- **test_corruption_round_trip.py** (23 connections) — `server/tests/integration/test_corruption_round_trip.py`
- **test_a_stale_full_row_save_keeps_the_stored_corruption()** (14 connections) — `server/tests/integration/test_corruption_round_trip.py`
- **test_corruption_and_its_cleanse_cooldown_round_trip()** (12 connections) — `server/tests/integration/test_corruption_round_trip.py`
- **_registry()** (7 connections) — `server/tests/integration/test_corruption_round_trip.py`
- **async_sessionmaker** (7 connections)
- **AsyncSession** (7 connections)
- **_cleanse_expiry()** (6 connections) — `server/tests/integration/test_corruption_round_trip.py`
- **cleanup_test_user()** (6 connections) — `server/tests/integration/test_corruption_round_trip.py`
- **_stats()** (6 connections) — `server/tests/integration/test_corruption_round_trip.py`
- **UUID** (6 connections)
- **_ledger()** (5 connections) — `server/tests/integration/test_corruption_round_trip.py`
- **asyncio** (2 connections)
- **datetime** (2 connections)
- **fixture** (1 connections)
- **usefixtures** (1 connections)
- **Integration test for corruption on the player registry (ADR-029 step 5c),…** (1 connections) — `server/tests/integration/test_corruption_round_trip.py`
- **upsert_player of a Player loaded before a corruption change keeps the new…** (1 connections) — `server/tests/integration/test_corruption_round_trip.py`
- **Yield a fresh user id; deleting it afterwards cascades to the player and its…** (1 connections) — `server/tests/integration/test_corruption_round_trip.py`

## Relationships

- [create_test_player](create_test_player.md) (6 shared connections)
- [CorruptionService](CorruptionService.md) (5 shared connections)
- [PlayerSavePreparer](PlayerSavePreparer.md) (3 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (2 shared connections)
- [FakeDatabase](FakeDatabase.md) (2 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (2 shared connections)
- [PlayerQuestsPart](PlayerQuestsPart.md) (1 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [player_service.py](player_service.py.md) (1 shared connections)
- [CorruptionTier](CorruptionTier.md) (1 shared connections)

## Source Files

- `server/tests/integration/test_corruption_round_trip.py`

## Audit Trail

- EXTRACTED: 60 (91%)
- INFERRED: 6 (9%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*