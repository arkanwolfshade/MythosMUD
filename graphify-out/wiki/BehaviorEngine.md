# BehaviorEngine

> 19 nodes

## Key Concepts

- **BehaviorEngine** (73 connections) — `server/npc/behavior_engine.py`
- **Test evaluate_condition() handles > operator.** (4 connections) — `server/tests/unit/npc/test_behavior_engine.py`
- **.get_behavior_engine()** (3 connections) — `server/npc/npc_base.py`
- **test_evaluate_condition_greater_equal()** (3 connections) — `server/tests/unit/npc/test_behavior_engine.py`
- **test_evaluate_condition_greater_than()** (3 connections) — `server/tests/unit/npc/test_behavior_engine.py`
- **test_evaluate_condition_less_equal()** (3 connections) — `server/tests/unit/npc/test_behavior_engine.py`
- **test_evaluate_condition_less_than()** (3 connections) — `server/tests/unit/npc/test_behavior_engine.py`
- **test_evaluate_equality_true()** (3 connections) — `server/tests/unit/npc/test_behavior_engine.py`
- **test_evaluate_numeric_comparison_false()** (3 connections) — `server/tests/unit/npc/test_behavior_engine.py`
- **test_register_action_handler()** (3 connections) — `server/tests/unit/npc/test_behavior_engine.py`
- **.__init__()** (2 connections) — `server/npc/behavior_engine.py`
- **.remove_rule()** (2 connections) — `server/npc/behavior_engine.py`
- **Deterministic behavior engine for NPCs. This engine evaluates rules based on…** (1 connections) — `server/npc/behavior_engine.py`
- **Initialize the behavior engine.** (1 connections) — `server/npc/behavior_engine.py`
- **Remove a behavior rule from the engine. Args: rule_name: Name of the rule to…** (1 connections) — `server/npc/behavior_engine.py`
- **Get the behavior engine for this NPC.** (1 connections) — `server/npc/npc_base.py`
- **Test _evaluate_equality() returns True for matching condition.** (1 connections) — `server/tests/unit/npc/test_behavior_engine.py`
- **Test _evaluate_numeric_comparison() returns False when condition not met.** (1 connections) — `server/tests/unit/npc/test_behavior_engine.py`
- **Test register_action_handler() registers handler.** (1 connections) — `server/tests/unit/npc/test_behavior_engine.py`

## Relationships

- [test_behavior_engine.py](test_behavior_engine.py.md) (21 shared connections)
- [Any](Any.md) (12 shared connections)
- [NPCBase](NPCBase.md) (5 shared connections)
- [test_add_rule_handles_exception](test_add_rule_handles_exception.md) (1 shared connections)
- [test_add_rule_success](test_add_rule_success.md) (1 shared connections)
- [test_evaluate_boolean_condition_false](test_evaluate_boolean_condition_false.md) (1 shared connections)
- [test_evaluate_boolean_condition_true](test_evaluate_boolean_condition_true.md) (1 shared connections)
- [test_evaluate_boolean_condition_variable](test_evaluate_boolean_condition_variable.md) (1 shared connections)
- [test_evaluate_boolean_condition_variable_false](test_evaluate_boolean_condition_variable_false.md) (1 shared connections)
- [test_evaluate_condition_unknown](test_evaluate_condition_unknown.md) (1 shared connections)
- [test_evaluate_equality_boolean_false](test_evaluate_equality_boolean_false.md) (1 shared connections)
- [test_evaluate_equality_boolean_true](test_evaluate_equality_boolean_true.md) (1 shared connections)

## Source Files

- `server/npc/behavior_engine.py`
- `server/npc/npc_base.py`
- `server/tests/unit/npc/test_behavior_engine.py`

## Audit Trail

- EXTRACTED: 90 (99%)
- INFERRED: 1 (1%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*