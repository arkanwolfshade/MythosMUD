# CombatService

> 165 nodes

## Key Concepts

- **CombatService** (209 connections) — `server/services/combat_service.py`
- **test_idle_movement_combat_gate.py** (31 connections) — `server/tests/unit/npc/test_idle_movement_combat_gate.py`
- **UUID** (23 connections)
- **CombatInstance** (19 connections)
- **CombatParticipant** (12 connections)
- **.__init__()** (10 connections) — `server/services/combat_service.py`
- **_start_fight()** (10 connections) — `server/tests/unit/npc/test_idle_movement_combat_gate.py`
- **test_combat_service_npc_in_combat.py** (8 connections) — `server/tests/unit/services/test_combat_service_npc_in_combat.py`
- **get_combat_service()** (7 connections) — `server/services/combat_service_state.py`
- **test_execute_idle_movement_blocked_then_resumes_after_combat()** (7 connections) — `server/tests/unit/npc/test_idle_movement_combat_gate.py`
- **test_process_wander_action_blocked_in_combat()** (7 connections) — `server/tests/unit/npc/test_idle_movement_combat_gate.py`
- **.finalize_attack_result()** (6 connections) — `server/services/combat_service.py`
- **.validate_melee_or_end_combat()** (6 connections) — `server/services/combat_service.py`
- **service_fixture()** (6 connections) — `server/tests/unit/npc/test_idle_movement_combat_gate.py`
- **test_passive_mob_wander_blocked_in_combat()** (6 connections) — `server/tests/unit/npc/test_idle_movement_combat_gate.py`
- **combat_service_state.py** (6 connections) — `server/services/combat_service_state.py`
- **.apply_damage_and_check_involuntary_flee()** (5 connections) — `server/services/combat_service.py`
- **.handle_attack_events_and_xp()** (5 connections) — `server/services/combat_service.py`
- **.validate_and_get_combat_participants()** (5 connections) — `server/services/combat_service.py`
- **move_spy_fixture()** (5 connections) — `server/tests/unit/npc/test_idle_movement_combat_gate.py`
- **_participant()** (5 connections) — `server/tests/unit/npc/test_idle_movement_combat_gate.py`
- **test_string_id_resolves_to_combat_through_uuid_mapping()** (5 connections) — `server/tests/unit/npc/test_idle_movement_combat_gate.py`
- **Fight** (4 connections) — `server/tests/unit/npc/test_idle_movement_combat_gate.py`
- **.apply_attack_damage()** (4 connections) — `server/services/combat_service.py`
- **.auto_progression_enabled()** (4 connections) — `server/services/combat_service.py`
- *... and 140 more nodes in this community*

## Relationships

- [combat_service_npc.py](combat_service_npc.py.md) (17 shared connections)
- [CombatParticipant](CombatParticipant.md) (14 shared connections)
- [TargetMatch](TargetMatch.md) (13 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (12 shared connections)
- [models/combat.py](models-combat.py.md) (11 shared connections)
- [combat_assist.py](combat_assist.py.md) (9 shared connections)
- [SuccessLevel](SuccessLevel.md) (9 shared connections)
- [combat_turn_participant_actions.py](combat_turn_participant_actions.py.md) (8 shared connections)
- [lifespan_startup.py](lifespan_startup.py.md) (7 shared connections)
- [NPCCombatIntegrationService](NPCCombatIntegrationService.md) (4 shared connections)
- [CombatCommandHandler](CombatCommandHandler.md) (4 shared connections)
- [player_service.py](player_service.py.md) (4 shared connections)

## Source Files

- `server/commands/combat_taunt.py`
- `server/services/combat_service.py`
- `server/services/combat_service_state.py`
- `server/services/npc_combat_integration_service.py`
- `server/tests/unit/npc/test_idle_movement_combat_gate.py`
- `server/tests/unit/services/test_combat_service_npc_in_combat.py`

## Audit Trail

- EXTRACTED: 326 (76%)
- INFERRED: 103 (24%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*