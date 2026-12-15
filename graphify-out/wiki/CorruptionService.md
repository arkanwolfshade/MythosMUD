# CorruptionService

> 53 nodes

## Key Concepts

- **CorruptionService** (41 connections) — `server/services/corruption_service.py`
- **test_corruption_service.py** (31 connections) — `server/tests/unit/services/test_corruption_service.py`
- **_harness()** (17 connections) — `server/tests/unit/services/test_corruption_service.py`
- **CorruptionActionOnCooldownError** (11 connections) — `server/services/corruption_service.py`
- **.perform_recovery_action()** (9 connections) — `server/services/corruption_service.py`
- **.apply_in()** (8 connections) — `server/services/corruption_service.py`
- **UUID** (8 connections)
- **CorruptionActionError** (7 connections) — `server/services/corruption_service.py`
- **.announce()** (7 connections) — `server/services/corruption_service.py`
- **.apply_corruption_adjustment()** (7 connections) — `server/services/corruption_service.py`
- **._notify_tier_crossing()** (6 connections) — `server/services/corruption_service.py`
- **_player_not_found()** (6 connections) — `server/services/corruption_service.py`
- **test_bypass_permanence_floor_allows_zero_and_still_logs()** (5 connections) — `server/tests/unit/services/test_corruption_service.py`
- **test_the_first_taint_is_a_tier_crossing_narrated_once()** (5 connections) — `server/tests/unit/services/test_corruption_service.py`
- **.get_cooldown_expiry()** (4 connections) — `server/services/corruption_service.py`
- **._send_corruption_update_event()** (4 connections) — `server/services/corruption_service.py`
- **_stats_writes()** (4 connections) — `server/tests/unit/services/test_corruption_service.py`
- **test_a_failed_commit_rolls_the_value_back_and_announces_nothing()** (4 connections) — `server/tests/unit/services/test_corruption_service.py`
- **test_a_tier_crossing_writes_the_cache_and_notifies_the_player()** (4 connections) — `server/tests/unit/services/test_corruption_service.py`
- **test_an_adjustment_commits_the_value_and_its_ledger_row_in_one_unit()** (4 connections) — `server/tests/unit/services/test_corruption_service.py`
- **test_an_adjustment_is_clamped_and_floored_once_touched()** (4 connections) — `server/tests/unit/services/test_corruption_service.py`
- **test_an_adjustment_pushes_a_player_update_event()** (4 connections) — `server/tests/unit/services/test_corruption_service.py`
- **test_an_unknown_player_is_a_validation_error()** (4 connections) — `server/tests/unit/services/test_corruption_service.py`
- **test_an_unknown_recovery_action_is_refused()** (4 connections) — `server/tests/unit/services/test_corruption_service.py`
- **test_cleanse_during_its_cooldown_changes_nothing()** (4 connections) — `server/tests/unit/services/test_corruption_service.py`
- *... and 28 more nodes in this community*

## Relationships

- [CorruptionTier](CorruptionTier.md) (9 shared connections)
- [player_service.py](player_service.py.md) (7 shared connections)
- [test_cleanse_command.py](test_cleanse_command.py.md) (5 shared connections)
- [test_corruption_round_trip.py](test_corruption_round_trip.py.md) (5 shared connections)
- [test_passive_corruption_flux_service.py](test_passive_corruption_flux_service.py.md) (5 shared connections)
- [lucidity_registry](lucidity_registry.md) (4 shared connections)
- [LucidityHarness](LucidityHarness.md) (3 shared connections)
- [admin_setstat_command.py](admin_setstat_command.py.md) (2 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (2 shared connections)
- [PassiveCorruptionFluxService](PassiveCorruptionFluxService.md) (2 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (2 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (2 shared connections)

## Source Files

- `server/services/corruption_service.py`
- `server/tests/unit/services/test_corruption_service.py`

## Audit Trail

- EXTRACTED: 139 (89%)
- INFERRED: 17 (11%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*