# test_level_service.py

> 71 nodes

## Key Concepts

- **test_level_service.py** (21 connections) — `server/tests/unit/game/test_level_service.py`
- **test_experience_procedures.py** (16 connections) — `server/tests/integration/test_experience_procedures.py`
- **LevelService** (15 connections) — `server/game/level_service.py`
- **_rig()** (14 connections) — `server/tests/unit/game/test_level_service.py`
- **level_service.py** (13 connections) — `server/game/level_service.py`
- **awarded()** (12 connections) — `server/models/player_xp.py`
- **test_a_save_of_a_copy_loaded_before_an_award_keeps_the_xp_and_level()** (12 connections) — `server/tests/integration/test_experience_procedures.py`
- **test_player_xp.py** (11 connections) — `server/tests/unit/models/test_player_xp.py`
- **test_an_award_through_the_registry_reaches_the_database()** (10 connections) — `server/tests/integration/test_experience_procedures.py`
- **asyncio** (10 connections)
- **level_for_xp()** (8 connections) — `server/models/player_xp.py`
- **_stored()** (7 connections) — `server/tests/integration/test_experience_procedures.py`
- **player_xp.py** (7 connections) — `server/models/player_xp.py`
- **test_level_for_xp_boundaries()** (6 connections) — `server/tests/integration/test_experience_procedures.py`
- **test_the_python_curve_is_the_sql_curve()** (6 connections) — `server/tests/integration/test_experience_procedures.py`
- **async_sessionmaker** (6 connections)
- **AsyncSession** (6 connections)
- **player_row()** (5 connections) — `server/tests/integration/test_experience_procedures.py`
- **_committed()** (5 connections) — `server/tests/unit/game/test_level_service.py`
- **_xp_events()** (5 connections) — `server/tests/unit/game/test_level_service.py`
- **XpChange** (4 connections) — `server/models/player_xp.py`
- **.grant_xp()** (4 connections) — `server/game/level_service.py`
- **.__init__()** (4 connections) — `server/game/level_service.py`
- **test_a_failed_commit_awards_nothing_and_tells_nobody()** (4 connections) — `server/tests/unit/game/test_level_service.py`
- **test_a_level_never_goes_down()** (4 connections) — `server/tests/unit/game/test_level_service.py`
- *... and 46 more nodes in this community*

## Relationships

- [PlayerRegistry](PlayerRegistry.md) (5 shared connections)
- [LucidityHarness](LucidityHarness.md) (4 shared connections)
- [server/dependencies.py](server-dependencies.py.md) (3 shared connections)
- [FakeDatabase](FakeDatabase.md) (3 shared connections)
- [lucidity_registry](lucidity_registry.md) (3 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (2 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (2 shared connections)
- [event_types.py](event_types.py.md) (2 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (2 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (1 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)

## Source Files

- `server/game/level_service.py`
- `server/models/player_xp.py`
- `server/tests/integration/test_experience_procedures.py`
- `server/tests/unit/game/test_level_service.py`
- `server/tests/unit/models/test_player_xp.py`

## Audit Trail

- EXTRACTED: 159 (96%)
- INFERRED: 7 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*