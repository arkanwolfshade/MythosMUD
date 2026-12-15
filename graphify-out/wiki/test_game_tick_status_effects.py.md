# test_game_tick_status_effects.py

> 25 nodes

## Key Concepts

- **test_game_tick_status_effects.py** (41 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **process_status_effects()** (31 connections) — `server/app/game_tick_status_effects.py`
- **_effect()** (20 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **asyncio** (19 connections)
- **test_a_drain_second_commits_the_lcd_loss_with_its_own_elapsed()** (8 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_a_drain_that_reached_its_floor_is_deleted()** (6 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_a_failed_second_changes_nothing_and_tells_nobody()** (6 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_a_follow_up_that_fails_does_not_undo_the_committed_second()** (6 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_a_database_error_is_tracked_and_never_kills_the_tick_loop()** (4 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_a_player_deleted_since_the_candidate_query_is_skipped()** (4 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_a_spell_effect_only_counts_down()** (4 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_an_effect_on_its_last_second_runs_and_then_ends()** (4 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_an_expired_login_ward_ends_the_grace_period()** (4 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_another_expiring_effect_does_not_touch_the_grace_period()** (4 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_damage_over_time_is_blocked_during_the_login_grace_period()** (4 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_damage_over_time_lowers_dp_and_tells_the_client()** (4 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_effects_run_only_on_a_game_second()** (4 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_heal_over_time_heals_the_live_dp_and_tells_the_client_after_the_commit()** (4 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_healing_at_full_dp_sends_no_dp_event()** (4 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_nobody_online_means_nothing_runs_or_advances()** (4 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_one_players_failure_does_not_stop_the_others()** (4 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_the_tick_does_nothing_without_a_registry()** (4 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **test_a_player_without_effects_is_never_loaded()** (3 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`
- **Once per game second: run, advance and expire the effects of every online…** (1 connections) — `server/app/game_tick_status_effects.py`
- **Unit tests for the status-effect tick over the player registry's effects part…** (1 connections) — `server/tests/unit/app/test_game_tick_status_effects.py`

## Relationships

- [game_tick_status_effects.py](game_tick_status_effects.py.md) (8 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (8 shared connections)
- [LucidityService](LucidityService.md) (8 shared connections)
- [PlayerEffectsPart](PlayerEffectsPart.md) (7 shared connections)
- [test_game_tick_processing.py](test_game_tick_processing.py.md) (2 shared connections)
- [test_registry_effects.py](test_registry_effects.py.md) (2 shared connections)
- [DatabaseError](DatabaseError.md) (2 shared connections)
- [CatatoniaObserverProtocol](CatatoniaObserverProtocol.md) (1 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (1 shared connections)
- [lucidity_registry](lucidity_registry.md) (1 shared connections)
- [LucidityHarness](LucidityHarness.md) (1 shared connections)
- [event_types.py](event_types.py.md) (1 shared connections)

## Source Files

- `server/app/game_tick_status_effects.py`
- `server/tests/unit/app/test_game_tick_status_effects.py`

## Audit Trail

- EXTRACTED: 114 (95%)
- INFERRED: 6 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*