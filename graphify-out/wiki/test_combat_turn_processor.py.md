# test_combat_turn_processor.py

> 50 nodes

## Key Concepts

- **test_combat_turn_processor.py** (45 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **asyncio** (28 connections)
- **CombatParticipant** (22 connections)
- **CombatAction** (9 connections)
- **_stale_queued_attack_rows()** (6 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_execute_participant_action_valid_queued_attack()** (6 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_execute_queued_attack_action()** (6 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_execute_queued_spell_without_magic_service()** (6 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **_unarmed_fallback_player_target_pair()** (6 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_execute_queued_flee_skip()** (5 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_execute_queued_unknown_action_logs()** (5 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_execute_round_stale_queued_attack_uses_default_action()** (5 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_execute_round_stops_once_a_turn_ends_the_combat()** (5 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_execute_round_with_participants()** (5 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_process_npc_turn_no_target()** (5 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_process_npc_turn_npc_dead()** (5 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_process_player_turn_casting_spell()** (5 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_process_player_turn_no_target()** (5 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_process_player_turn_player_unconscious()** (5 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_apply_spell_effects()** (4 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_build_spell_target_npc()** (4 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_execute_default_action_no_target()** (4 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_execute_round_skips_dead_participant()** (4 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_execute_round_skips_npc_removed_from_world()** (4 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **test_get_spell_for_action_missing_spell()** (4 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- *... and 25 more nodes in this community*

## Relationships

- [CombatTurnProcessor](CombatTurnProcessor.md) (26 shared connections)
- [test_process_player_turn_fallback_to_basic_unarmed_damage_when_no_player_from_persistence](test_process_player_turn_fallback_to_basic_unarmed_damage_when_no_player_from_persistence.md) (7 shared connections)
- [combat_turn_processor](combat_turn_processor.md) (3 shared connections)
- [test_process_game_tick_tick_not_reached](test_process_game_tick_tick_not_reached.md) (2 shared connections)
- [test_execute_round_no_participants](test_execute_round_no_participants.md) (2 shared connections)
- [test_process_npc_turn_no_participant_id](test_process_npc_turn_no_participant_id.md) (2 shared connections)
- [test_process_player_turn_no_participant_id](test_process_player_turn_no_participant_id.md) (2 shared connections)
- [test_process_game_tick_disabled](test_process_game_tick_disabled.md) (2 shared connections)
- [test_process_game_tick_triggers_execute_round](test_process_game_tick_triggers_execute_round.md) (2 shared connections)
- [test_process_game_tick_inactive_combat](test_process_game_tick_inactive_combat.md) (2 shared connections)
- [models/combat.py](models-combat.py.md) (1 shared connections)
- [SuccessLevel](SuccessLevel.md) (1 shared connections)

## Source Files

- `server/tests/unit/services/test_combat_turn_processor.py`

## Audit Trail

- EXTRACTED: 127 (84%)
- INFERRED: 24 (16%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*