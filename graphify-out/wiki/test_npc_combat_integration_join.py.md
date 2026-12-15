# test_npc_combat_integration_join.py

> 34 nodes

## Key Concepts

- **test_combat_attack.py** (23 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **asyncio** (13 connections)
- **test_execute_combat_action_reports_the_foe_when_already_engaged()** (5 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **test_execute_phantom_combat_action_success()** (5 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **test_run_handle_attack_command_routes_phantom_target()** (5 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **test_execute_attack_on_npc_goes_through_the_normal_attack_path()** (4 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **test_execute_combat_action_failure_message()** (4 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **test_execute_phantom_combat_action_already_dissipated()** (4 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **test_get_combat_action_context_missing_player()** (4 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **test_run_handle_attack_command_blocked_by_rest()** (4 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **test_run_handle_attack_command_success_path()** (4 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **test_validate_attack_player_and_room_incapacitated()** (4 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **test_validate_attack_player_and_room_missing_target()** (4 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **test_validate_attack_player_and_room_no_combat_zone()** (4 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **test_validate_attack_target_and_action_invalid()** (4 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **mock_handler()** (3 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **test_resolve_combat_damage_unarmed_fallback()** (3 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **fixture** (1 connections)
- **Unit tests for server.commands.combat_attack (attack preconditions and…** (1 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **_get_combat_action_context errors when player not in persistence.** (1 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **Without registry, damage comes from config unarmed value.** (1 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **When npc_combat_service returns False, user sees cannot attack message.** (1 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **#833: an engaged player is told which foe they are on, not the generic 'cannot…** (1 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **#833: assist attacks an already-resolved NPC via the same path as `attack` (so…** (1 connections) — `server/tests/unit/commands/test_combat_attack.py`
- **check_and_interrupt_rest non-None short-circuits attack.** (1 connections) — `server/tests/unit/commands/test_combat_attack.py`
- *... and 9 more nodes in this community*

## Relationships

- [NpcDisposition](NpcDisposition.md) (15 shared connections)
- [models/combat.py](models-combat.py.md) (4 shared connections)
- [CombatParticipant](CombatParticipant.md) (2 shared connections)
- [test_utility_threat.py](test_utility_threat.py.md) (2 shared connections)
- [test_spell_targeting.py](test_spell_targeting.py.md) (1 shared connections)

## Source Files

- `server/tests/unit/commands/test_combat_attack.py`

## Audit Trail

- EXTRACTED: 67 (97%)
- INFERRED: 2 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*