# combat_flee_handler.py

> 32 nodes

## Key Concepts

- **combat_flee_handler.py** (24 connections) — `server/services/combat_flee_handler.py`
- **execute_voluntary_flee()** (19 connections) — `server/services/combat_flee_handler.py`
- **try_voluntary_flee_roll()** (11 connections) — `server/services/combat_flee_handler.py`
- **UUID** (11 connections)
- **_FleeFreeHitsCombatService** (9 connections) — `server/services/combat_flee_handler.py`
- **_check_involuntary_flee()** (7 connections) — `server/services/combat_flee_handler.py`
- **_ordered_free_hit_attackers()** (7 connections) — `server/services/combat_flee_handler.py`
- **_acting_opponents()** (6 connections) — `server/services/combat_flee_handler.py`
- **_deliver_one_flee_free_hit()** (6 connections) — `server/services/combat_flee_handler.py`
- **CombatInstance** (6 connections)
- **_handle_failed_voluntary_flee()** (5 connections) — `server/services/combat_flee_handler.py`
- **_resolve_free_hit_damage()** (5 connections) — `server/services/combat_flee_handler.py`
- **.get_combat()** (4 connections) — `server/services/combat_flee_handler.py`
- **.process_attack()** (4 connections) — `server/services/combat_flee_handler.py`
- **CombatParticipant** (4 connections)
- **.remove_participant()** (3 connections) — `server/services/combat_flee_handler.py`
- **Any** (2 connections)
- **CombatResult** (1 connections)
- **Protocol** (1 connections)
- **Combat flee handler for involuntary and voluntary flee logic. Handles checking…** (1 connections) — `server/services/combat_flee_handler.py`
- **Opponents who can act and are not dead (same filter as try_voluntary_flee_roll).** (1 connections) — `server/services/combat_flee_handler.py`
- **Opponents in turn_order first, then any remaining sorted by participant_id.** (1 connections) — `server/services/combat_flee_handler.py`
- **Resolve damage for one free hit (NPC vs player resolvers).** (1 connections) — `server/services/combat_flee_handler.py`
- **Apply one free hit. Returns False when the free-hit loop should stop.** (1 connections) — `server/services/combat_flee_handler.py`
- **Execute voluntary flee for a combat participant (shared by /flee command and…** (1 connections) — `server/services/combat_flee_handler.py`
- *... and 7 more nodes in this community*

## Relationships

- [test_combat_flee_handler.py](test_combat_flee_handler.py.md) (14 shared connections)
- [LucidityService](LucidityService.md) (6 shared connections)
- [run_flee_effect](run_flee_effect.md) (3 shared connections)
- [asyncio](asyncio.md) (3 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (2 shared connections)
- [test_combat_flee_helpers.py](test_combat_flee_helpers.py.md) (2 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)
- [test_execute_voluntary_flee_move_fails_returns_false](test_execute_voluntary_flee_move_fails_returns_false.md) (1 shared connections)
- [test_execute_voluntary_flee_no_exits_returns_false](test_execute_voluntary_flee_no_exits_returns_false.md) (1 shared connections)
- [test_execute_voluntary_flee_roll_fail_consumes_action](test_execute_voluntary_flee_roll_fail_consumes_action.md) (1 shared connections)
- [CombatService](CombatService.md) (1 shared connections)
- [models/combat.py](models-combat.py.md) (1 shared connections)

## Source Files

- `server/services/combat_flee_handler.py`

## Audit Trail

- EXTRACTED: 92 (99%)
- INFERRED: 1 (1%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*