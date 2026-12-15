# CombatParticipant

> 33 nodes

## Key Concepts

- **CombatParticipant** (17 connections)
- **CombatInstance** (15 connections)
- **._execute_queued_action()** (12 connections) — `server/services/combat_turn_processor.py`
- **._execute_spell_action()** (12 connections) — `server/services/combat_turn_processor.py`
- **CombatAction** (9 connections)
- **._execute_default_action()** (7 connections) — `server/services/combat_turn_processor.py`
- **._get_player_and_room_for_spell()** (7 connections) — `server/services/combat_turn_processor.py`
- **._build_spell_target()** (6 connections) — `server/services/combat_turn_processor.py`
- **._execute_attack_action()** (6 connections) — `server/services/combat_turn_processor.py`
- **._execute_protect_action()** (6 connections) — `server/services/combat_turn_processor.py`
- **._execute_taunt_action()** (6 connections) — `server/services/combat_turn_processor.py`
- **._finalize_spell_execution()** (6 connections) — `server/services/combat_turn_processor.py`
- **._get_spell_for_action()** (6 connections) — `server/services/combat_turn_processor.py`
- **._apply_spell_effects()** (5 connections) — `server/services/combat_turn_processor.py`
- **._handle_flee_skip_action()** (5 connections) — `server/services/combat_turn_processor.py`
- **._process_npc_turn()** (5 connections) — `server/services/combat_turn_processor.py`
- **._process_player_turn()** (5 connections) — `server/services/combat_turn_processor.py`
- **._log_unknown_action()** (4 connections) — `server/services/combat_turn_processor.py`
- **Any** (4 connections)
- **Delegate to participant actions module.** (2 connections) — `server/services/combat_turn_processor.py`
- **Execute a queued action for a participant. Args: combat: Combat instance…** (1 connections) — `server/services/combat_turn_processor.py`
- **Execute a queued taunt (#833): graded Intimidate/Fighting roll, then the hate-…** (1 connections) — `server/services/combat_turn_processor.py`
- **Execute a queued protect (#991): Fighting roll, then cover over the ally and a…** (1 connections) — `server/services/combat_turn_processor.py`
- **Execute a queued attack action.** (1 connections) — `server/services/combat_turn_processor.py`
- **Execute a queued spell action via the magic service.** (1 connections) — `server/services/combat_turn_processor.py`
- *... and 8 more nodes in this community*

## Relationships

- [CombatTurnProcessor](CombatTurnProcessor.md) (24 shared connections)
- [MagicService](MagicService.md) (1 shared connections)
- [TargetMatch](TargetMatch.md) (1 shared connections)

## Source Files

- `server/services/combat_turn_processor.py`

## Audit Trail

- EXTRACTED: 90 (98%)
- INFERRED: 2 (2%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*