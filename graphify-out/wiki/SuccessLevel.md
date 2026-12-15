# SuccessLevel

> 115 nodes

## Key Concepts

- **SuccessLevel** (53 connections) — `server/game/skill_service.py`
- **test_combat_protect_action.py** (38 connections) — `server/tests/unit/services/test_combat_protect_action.py`
- **test_combat_taunt_action.py** (35 connections) — `server/tests/unit/services/test_combat_taunt_action.py`
- **combat_protect_action.py** (28 connections) — `server/services/combat_protect_action.py`
- **combat_taunt_action.py** (27 connections) — `server/services/combat_taunt_action.py`
- **test_combat_status_segments.py** (23 connections) — `server/tests/unit/services/test_combat_status_segments.py`
- **resolve_protect_action()** (22 connections) — `server/services/combat_protect_action.py`
- **CombatAction** (21 connections) — `server/models/combat.py`
- **resolve_taunt_action()** (21 connections) — `server/services/combat_taunt_action.py`
- **_doubles()** (21 connections) — `server/tests/unit/services/test_combat_protect_action.py`
- **asyncio** (20 connections)
- **intercept_for_guard()** (18 connections) — `server/services/combat_protect_action.py`
- **combat_turn_processor.py** (16 connections) — `server/services/combat_turn_processor.py`
- **apply_taunt()** (15 connections) — `server/services/aggro_threat.py`
- **_doubles()** (14 connections) — `server/tests/unit/services/test_combat_taunt_action.py`
- **_hate()** (14 connections) — `server/tests/unit/services/test_combat_taunt_action.py`
- **asyncio** (12 connections)
- **_Broadcaster** (9 connections) — `server/tests/unit/services/test_combat_status_segments.py`
- **_apply_taunt_outcome()** (8 connections) — `server/services/combat_taunt_action.py`
- **taunt_outcome_line()** (8 connections) — `server/services/combat_taunt_action.py`
- **_covered_fight()** (8 connections) — `server/tests/unit/services/test_combat_protect_action.py`
- **_hate()** (8 connections) — `server/tests/unit/services/test_combat_protect_action.py`
- **test_failure_and_fumble_do_nothing_but_still_announce()** (8 connections) — `server/tests/unit/services/test_combat_protect_action.py`
- **_Fight** (7 connections) — `server/tests/unit/services/test_combat_protect_action.py`
- **_broadcast_switches()** (7 connections) — `server/services/combat_protect_action.py`
- *... and 90 more nodes in this community*

## Relationships

- [CombatParticipant](CombatParticipant.md) (39 shared connections)
- [aggro_threat.py](aggro_threat.py.md) (24 shared connections)
- [NpcDisposition](NpcDisposition.md) (17 shared connections)
- [models/combat.py](models-combat.py.md) (12 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (12 shared connections)
- [CombatService](CombatService.md) (9 shared connections)
- [CombatTurnProcessor](CombatTurnProcessor.md) (8 shared connections)
- [log_and_raise](log_and_raise.md) (7 shared connections)
- [.set_player_skills](set_player_skills.md) (6 shared connections)
- [test_utility_threat.py](test_utility_threat.py.md) (3 shared connections)
- [test_nats_message_handler.py](test_nats_message_handler.py.md) (3 shared connections)
- [combat_service_npc.py](combat_service_npc.py.md) (2 shared connections)

## Source Files

- `server/game/skill_service.py`
- `server/models/combat.py`
- `server/services/aggro_threat.py`
- `server/services/combat_protect_action.py`
- `server/services/combat_taunt_action.py`
- `server/services/combat_turn_processor.py`
- `server/tests/unit/services/test_combat_protect_action.py`
- `server/tests/unit/services/test_combat_status_segments.py`
- `server/tests/unit/services/test_combat_taunt_action.py`

## Audit Trail

- EXTRACTED: 408 (88%)
- INFERRED: 54 (12%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*