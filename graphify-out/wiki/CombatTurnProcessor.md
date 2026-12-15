# CombatTurnProcessor

> 21 nodes

## Key Concepts

- **CombatTurnProcessor** (76 connections) — `server/services/combat_turn_processor.py`
- **._execute_participant_action()** (7 connections) — `server/services/combat_turn_processor.py`
- **._execute_round()** (7 connections) — `server/services/combat_turn_processor.py`
- **._is_npc_still_in_world()** (6 connections) — `server/services/combat_turn_processor.py`
- **.process_game_tick()** (5 connections) — `server/services/combat_turn_processor.py`
- **._load_round_actions()** (4 connections) — `server/services/combat_turn_processor.py`
- **._resolve_npc_participant_to_string_id()** (4 connections) — `server/services/combat_turn_processor.py`
- **._npc_id_in_active_npcs()** (3 connections) — `server/services/combat_turn_processor.py`
- **test_combat_turn_processor_init()** (3 connections) — `server/tests/unit/services/test_combat_turn_processor.py`
- **.__init__()** (2 connections) — `server/services/combat_turn_processor.py`
- **UUID** (2 connections)
- **Resolve NPC participant UUID to string npc_id via combat integration service.** (1 connections) — `server/services/combat_turn_processor.py`
- **Return True if npc_id_str is in the lifecycle manager's active_npcs.** (1 connections) — `server/services/combat_turn_processor.py`
- **Load queued actions for the next round into combat.round_actions. Actions are…** (1 connections) — `server/services/combat_turn_processor.py`
- **Execute one participant's action for the round (queued or default). Call only…** (1 connections) — `server/services/combat_turn_processor.py`
- **Execute all actions for a round - all participants act sequentially in…** (1 connections) — `server/services/combat_turn_processor.py`
- **Handles combat turn processing and auto-progression.** (1 connections) — `server/services/combat_turn_processor.py`
- **Initialize the turn processor. Args: combat_service: Reference to the parent…** (1 connections) — `server/services/combat_turn_processor.py`
- **Process game tick for combat auto-progression. Args: current_tick: Current game…** (1 connections) — `server/services/combat_turn_processor.py`
- **Return True if an NPC participant is still in the lifecycle active_npcs (not…** (1 connections) — `server/services/combat_turn_processor.py`
- **Test CombatTurnProcessor initialization.** (1 connections) — `server/tests/unit/services/test_combat_turn_processor.py`

## Relationships

- [test_combat_turn_processor.py](test_combat_turn_processor.py.md) (26 shared connections)
- [CombatParticipant](CombatParticipant.md) (24 shared connections)
- [SuccessLevel](SuccessLevel.md) (8 shared connections)
- [test_utility_threat.py](test_utility_threat.py.md) (5 shared connections)
- [CombatService](CombatService.md) (2 shared connections)
- [test_process_player_turn_fallback_to_basic_unarmed_damage_when_no_player_from_persistence](test_process_player_turn_fallback_to_basic_unarmed_damage_when_no_player_from_persistence.md) (2 shared connections)
- [combat_turn_processor](combat_turn_processor.md) (1 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [test_execute_round_no_participants](test_execute_round_no_participants.md) (1 shared connections)
- [test_process_game_tick_disabled](test_process_game_tick_disabled.md) (1 shared connections)
- [test_process_game_tick_inactive_combat](test_process_game_tick_inactive_combat.md) (1 shared connections)
- [test_process_game_tick_tick_not_reached](test_process_game_tick_tick_not_reached.md) (1 shared connections)

## Source Files

- `server/services/combat_turn_processor.py`
- `server/tests/unit/services/test_combat_turn_processor.py`

## Audit Trail

- EXTRACTED: 63 (61%)
- INFERRED: 40 (39%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*