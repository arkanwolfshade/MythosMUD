# roll_character_stats

> 69 nodes

## Key Concepts

- **roll_character_stats()** (26 connections) — `server/api/character_creation.py`
- **test_character_creation.py** (17 connections) — `server/tests/unit/api/test_character_creation.py`
- **validate_character_stats()** (15 connections) — `server/api/character_creation.py`
- **RollStatsRequest** (14 connections)
- **asyncio** (14 connections)
- **TestRollCharacterStats** (12 connections) — `server/tests/unit/api/test_character_creation.py`
- **_roll_stats_with_profession_preview()** (12 connections) — `server/api/character_creation.py`
- **_convert_stat_summary_to_stat_summary_model()** (11 connections) — `server/api/character_creation.py`
- **_dispatch_roll_stats()** (10 connections) — `server/api/character_creation.py`
- **_raise_roll_stats_error()** (8 connections) — `server/api/character_creation.py`
- **_roll_stats_raw()** (8 connections) — `server/api/character_creation.py`
- **_roll_stats_with_class()** (8 connections) — `server/api/character_creation.py`
- **_raise_roll_stats_validation_error()** (7 connections) — `server/api/character_creation.py`
- **_stats_to_rolled_stats()** (7 connections) — `server/api/character_creation.py`
- **TestValidateCharacterStats** (6 connections) — `server/tests/unit/api/test_character_creation.py`
- **.test_roll_character_stats_profession_not_found()** (6 connections) — `server/tests/unit/api/test_character_creation.py`
- **.test_roll_character_stats_rate_limit()** (6 connections) — `server/tests/unit/api/test_character_creation.py`
- **StatsGenerator** (6 connections)
- **.test_roll_character_stats_not_authenticated()** (5 connections) — `server/tests/unit/api/test_character_creation.py`
- **.test_roll_character_stats_persistence_not_available()** (5 connections) — `server/tests/unit/api/test_character_creation.py`
- **.test_roll_character_stats_shutdown_pending()** (5 connections) — `server/tests/unit/api/test_character_creation.py`
- **.test_roll_character_stats_with_class()** (5 connections) — `server/tests/unit/api/test_character_creation.py`
- **.test_roll_character_stats_with_profession()** (5 connections) — `server/tests/unit/api/test_character_creation.py`
- **RollStatsResponse** (5 connections)
- **fixture** (5 connections)
- *... and 44 more nodes in this community*

## Relationships

- [LoggedHTTPException](LoggedHTTPException.md) (30 shared connections)
- [server/dependencies.py](server-dependencies.py.md) (17 shared connections)
- [DatabaseError](DatabaseError.md) (4 shared connections)
- [ValidationError](ValidationError.md) (4 shared connections)
- [Stats](Stats.md) (3 shared connections)
- [models/user.py](models-user.py.md) (1 shared connections)

## Source Files

- `server/api/character_creation.py`
- `server/tests/unit/api/test_character_creation.py`

## Audit Trail

- EXTRACTED: 170 (93%)
- INFERRED: 12 (7%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*