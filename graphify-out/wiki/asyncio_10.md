# asyncio

> 22 nodes

## Key Concepts

- **asyncio** (19 connections)
- **.check_involuntary_flee()** (10 connections) — `server/services/combat_service.py`
- **test_involuntary_flee_waits_out_its_cooldown()** (8 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_involuntary_flee_blocked_by_tier_and_damage_starts_no_cooldown()** (7 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_involuntary_flee_starts_its_cooldown_in_one_commit()** (7 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_check_involuntary_flee_without_a_registry_returns_false()** (5 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_check_involuntary_flee_zero_max_dp_returns_false()** (5 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_execute_voluntary_flee_free_hits_error_logged()** (5 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_execute_voluntary_flee_missing_participant_returns_false()** (5 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_execute_voluntary_flee_success_moves_player()** (5 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_involuntary_flee_for_a_target_the_registry_does_not_know_counts_them_lucid()** (5 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_execute_flee_failed_free_hits_missing_combat_noop()** (4 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **timedelta** (2 connections)
- **parametrize** (1 connections)
- **Return True if player should involuntarily flee due to lucidity effects.** (1 connections) — `server/services/combat_service.py`
- **execute_voluntary_flee returns False when participant not in combat.** (1 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **Successful flee ends combat and moves player.** (1 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **check_involuntary_flee returns False when max_dp is zero.** (1 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **Without the registry neither the tier nor the cooldown can be read.** (1 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **The target's tier comes from the registry; a check that does not pass leaves no…** (1 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **Free hit execution errors are logged but flee still fails.** (1 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **Missing combat is a no-op (no process_attack).** (1 connections) — `server/tests/unit/services/test_combat_flee_handler.py`

## Relationships

- [test_combat_flee_handler.py](test_combat_flee_handler.py.md) (26 shared connections)
- [lucidity_registry](lucidity_registry.md) (4 shared connections)
- [CombatService](CombatService.md) (3 shared connections)
- [combat_flee_handler.py](combat_flee_handler.py.md) (3 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (3 shared connections)
- [test_execute_voluntary_flee_move_fails_returns_false](test_execute_voluntary_flee_move_fails_returns_false.md) (1 shared connections)
- [test_execute_voluntary_flee_no_exits_returns_false](test_execute_voluntary_flee_no_exits_returns_false.md) (1 shared connections)
- [test_execute_voluntary_flee_roll_fail_consumes_action](test_execute_voluntary_flee_roll_fail_consumes_action.md) (1 shared connections)

## Source Files

- `server/services/combat_service.py`
- `server/tests/unit/services/test_combat_flee_handler.py`

## Audit Trail

- EXTRACTED: 63 (91%)
- INFERRED: 6 (9%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*