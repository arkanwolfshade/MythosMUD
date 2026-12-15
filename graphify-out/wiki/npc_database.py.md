# npc_database.py

> 44 nodes

## Key Concepts

- **npc_database.py** (31 connections) — `server/npc_database.py`
- **test_npc_database.py** (26 connections) — `server/tests/unit/infrastructure/test_npc_database.py`
- **get_npc_session()** (20 connections) — `server/npc_database.py`
- **_initialize_npc_database()** (13 connections) — `server/npc_database.py`
- **init_npc_db()** (11 connections) — `server/npc_database.py`
- **get_npc_database_path()** (10 connections) — `server/npc_database.py`
- **_build_npc_connect_args()** (9 connections) — `server/npc_database.py`
- **get_npc_session_maker()** (8 connections) — `server/npc_database.py`
- **_build_npc_pool_kwargs()** (7 connections) — `server/npc_database.py`
- **ensure_npc_database_directory()** (6 connections) — `server/npc_database.py`
- **_resolve_npc_database_url()** (6 connections) — `server/npc_database.py`
- **reset_npc_database()** (5 connections) — `server/npc_database.py`
- **TestBuildNpcPoolKwargs** (4 connections) — `server/tests/unit/infrastructure/test_npc_database.py`
- **reset_state()** (4 connections) — `server/tests/unit/infrastructure/test_npc_database.py`
- **.test_get_npc_session_maker()** (4 connections) — `server/tests/unit/infrastructure/test_npc_database.py`
- **.test_reset_npc_database_resets_state()** (4 connections) — `server/tests/unit/infrastructure/test_npc_database.py`
- **TestNPCSessionMaker** (3 connections) — `server/tests/unit/infrastructure/test_npc_database.py`
- **TestResetNPCDatabase** (3 connections) — `server/tests/unit/infrastructure/test_npc_database.py`
- **_track_npc_engine_creation_loop()** (3 connections) — `server/npc_database.py`
- **.test_production_database_uses_configured_pool_settings()** (3 connections) — `server/tests/unit/infrastructure/test_npc_database.py`
- **.test_test_database_uses_nullpool()** (2 connections) — `server/tests/unit/infrastructure/test_npc_database.py`
- **async_sessionmaker** (2 connections)
- **AsyncSession** (2 connections)
- **Path** (1 connections)
- **fixture** (1 connections)
- *... and 19 more nodes in this community*

## Relationships

- [patch](patch.md) (17 shared connections)
- [close_npc_db](close_npc_db.md) (10 shared connections)
- [log_and_raise](log_and_raise.md) (7 shared connections)
- [ValidationError](ValidationError.md) (6 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (5 shared connections)
- [TestGetNPCDatabasePath](TestGetNPCDatabasePath.md) (3 shared connections)
- [test_npc_definitions_api.py](test_npc_definitions_api.py.md) (3 shared connections)
- [command_error](command_error.md) (3 shared connections)
- [migrate_combat_data.py](migrate_combat_data.py.md) (3 shared connections)
- [event_types.py](event_types.py.md) (3 shared connections)
- [NPCStartupService](NPCStartupService.md) (3 shared connections)
- [test_rate_overrides.py](test_rate_overrides.py.md) (2 shared connections)

## Source Files

- `server/npc_database.py`
- `server/tests/unit/infrastructure/test_npc_database.py`

## Audit Trail

- EXTRACTED: 135 (97%)
- INFERRED: 4 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*