# test_player_effect_repository.py

> 24 nodes

## Key Concepts

- **test_player_effect_repository.py** (13 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`
- **PlayerEffectRepository** (12 connections) — `server/persistence/repositories/player_effect_repository.py`
- **FakeDb** (10 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`
- **_Result** (5 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`
- **.__init__()** (5 connections) — `server/async_persistence.py`
- **test_a_database_failure_raises_database_error()** (5 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`
- **_repo()** (4 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`
- **test_candidates_are_asked_for_in_one_query_and_come_back_as_uuids()** (4 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`
- **test_nobody_online_asks_nothing()** (4 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`
- **_db()** (3 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`
- **asyncio** (3 connections)
- **UUID** (3 connections)
- **.execute()** (2 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`
- **.all()** (2 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`
- **.__init__()** (2 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`
- **fixture** (2 connections)
- **.__call__()** (1 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`
- **.commit()** (1 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`
- **.scalars()** (1 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`
- **EventBus** (1 connections)
- **Initialize the async persistence layer: a facade over focused async…** (1 connections) — `server/async_persistence.py`
- **Repository for the player_effects table: the tick's candidate query.** (1 connections) — `server/persistence/repositories/player_effect_repository.py`
- **Unit tests for PlayerEffectRepository (ADR-019, ADR-029 steps 3b-i and 6d). The…** (1 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`
- **Records (sql, params) per execute; ``ids`` is what every execute returns.** (1 connections) — `server/tests/unit/persistence/test_player_effect_repository.py`

## Relationships

- [DatabaseError](DatabaseError.md) (4 shared connections)
- [log_and_raise](log_and_raise.md) (3 shared connections)
- [PlayerRepository](PlayerRepository.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (1 shared connections)

## Source Files

- `server/async_persistence.py`
- `server/persistence/repositories/player_effect_repository.py`
- `server/tests/unit/persistence/test_player_effect_repository.py`

## Audit Trail

- EXTRACTED: 44 (90%)
- INFERRED: 5 (10%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*