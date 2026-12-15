# test_game_tick_processing.py

> 53 nodes

## Key Concepts

- **test_game_tick_processing.py** (45 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **FastAPI** (18 connections)
- **_validate_app_state_for_status_effects()** (13 connections) — `server/app/game_tick_status_effects.py`
- **asyncio** (12 connections)
- **update_world_presence()** (11 connections) — `server/app/game_tick_processing.py`
- **_world_app()** (9 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **_SweepCounter** (5 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **player_registry_sweep_ticks()** (5 connections) — `server/app/game_tick_processing.py`
- **test_schedule_player_registry_sweep_runs_on_its_tick_only()** (5 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **test_process_casting_progress_calls_magic_service()** (4 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **test_process_combat_cleanup_no_service()** (4 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **test_process_combat_cleanup_runs_on_interval()** (4 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **test_process_combat_cleanup_skips_off_interval()** (4 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **test_process_combat_tick_calls_service()** (4 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **test_process_dp_decay_and_death_no_service()** (4 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **test_process_npc_maintenance_runs_on_interval()** (4 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **test_process_npc_maintenance_skipped_while_world_is_paused()** (4 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **test_validate_app_state_for_status_effects_connection_manager_is_none()** (4 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **test_validate_app_state_for_status_effects_container_is_none()** (4 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **test_validate_app_state_for_status_effects_no_async_persistence()** (4 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **test_validate_app_state_for_status_effects_no_connection_manager()** (4 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **test_validate_app_state_for_status_effects_no_container()** (4 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **test_validate_app_state_for_status_effects_valid()** (4 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **_SweepContainer** (3 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- **test_cleanup_decayed_corpses_no_persistence()** (3 connections) — `server/tests/unit/app/test_game_tick_processing.py`
- *... and 28 more nodes in this community*

## Relationships

- [game_tick_status_effects.py](game_tick_status_effects.py.md) (31 shared connections)
- [test_game_tick_status_effects.py](test_game_tick_status_effects.py.md) (2 shared connections)
- [TaskRegistry](TaskRegistry.md) (1 shared connections)
- [MythosTickScheduler](MythosTickScheduler.md) (1 shared connections)

## Source Files

- `server/app/game_tick_processing.py`
- `server/app/game_tick_status_effects.py`
- `server/tests/unit/app/test_game_tick_processing.py`

## Audit Trail

- EXTRACTED: 127 (94%)
- INFERRED: 8 (6%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*