# test_combat_flee_handler.py

> 35 nodes

## Key Concepts

- **test_combat_flee_handler.py** (37 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **_make_participant()** (27 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **execute_flee_failed_free_hits()** (14 connections) — `server/services/combat_flee_handler.py`
- **_make_npc_participant()** (9 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **_alive_result()** (7 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_execute_flee_failed_free_hits_one_opponent()** (7 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_execute_flee_failed_free_hits_stops_on_combat_ended()** (7 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_execute_flee_failed_free_hits_stops_on_target_died()** (7 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_execute_flee_failed_free_hits_two_opponents_turn_order()** (7 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_execute_flee_failed_free_hits_no_opponents_noop()** (6 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_execute_voluntary_flee_no_room_returns_false()** (5 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_try_voluntary_flee_roll_dead_opponent_not_counted()** (4 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_try_voluntary_flee_roll_opponents_reduce_chance()** (4 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_try_voluntary_flee_roll_roll_above_chance_fails()** (4 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_try_voluntary_flee_roll_roll_below_chance_succeeds()** (4 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **test_try_voluntary_flee_roll_zero_exits_returns_false()** (4 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **UUID** (3 connections)
- **CombatParticipant** (2 connections)
- **CombatResult** (1 connections)
- **On failed voluntary flee, each acting opponent gets one free attack on the…** (1 connections) — `server/services/combat_flee_handler.py`
- **Unit tests for combat flee handler (voluntary flee roll and…** (1 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **execute_voluntary_flee returns False when get_room_by_id returns None.** (1 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **Create a combat participant that can act.** (1 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **Create an NPC combat participant that can act.** (1 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- **With zero exits, flee always fails.** (1 connections) — `server/tests/unit/services/test_combat_flee_handler.py`
- *... and 10 more nodes in this community*

## Relationships

- [asyncio](asyncio.md) (26 shared connections)
- [combat_flee_handler.py](combat_flee_handler.py.md) (14 shared connections)
- [test_execute_voluntary_flee_move_fails_returns_false](test_execute_voluntary_flee_move_fails_returns_false.md) (2 shared connections)
- [test_execute_voluntary_flee_no_exits_returns_false](test_execute_voluntary_flee_no_exits_returns_false.md) (2 shared connections)
- [test_execute_voluntary_flee_roll_fail_consumes_action](test_execute_voluntary_flee_roll_fail_consumes_action.md) (2 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (2 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [lucidity_registry](lucidity_registry.md) (1 shared connections)
- [models/combat.py](models-combat.py.md) (1 shared connections)

## Source Files

- `server/services/combat_flee_handler.py`
- `server/tests/unit/services/test_combat_flee_handler.py`

## Audit Trail

- EXTRACTED: 113 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*