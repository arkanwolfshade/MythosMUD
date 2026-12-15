# combat_service_npc.py

> 134 nodes

## Key Concepts

- **combat_service_npc.py** (32 connections) — `server/services/combat_service_npc.py`
- **test_combat_service_npc_helpers.py** (30 connections) — `server/tests/unit/services/test_combat_service_npc_helpers.py`
- **combat_taunt.py** (29 connections) — `server/commands/combat_taunt.py`
- **TauntCommandHandler** (28 connections) — `server/commands/combat_taunt.py`
- **test_combat_taunt.py** (27 connections) — `server/tests/unit/commands/test_combat_taunt.py`
- **AppWithState** (15 connections) — `server/commands/combat_app_protocols.py`
- **_validate_taunt_context()** (12 connections) — `server/commands/combat_taunt.py`
- **get_combat_id_for_npc()** (12 connections) — `server/services/combat_service_npc.py`
- **run_handle_taunt_command()** (11 connections) — `server/commands/combat_taunt.py`
- **find_participant_uuid_by_string_id()** (11 connections) — `server/services/combat_service_npc.py`
- **resolve_npc_participant_id_in_combat()** (11 connections) — `server/services/combat_service_npc.py`
- **_queue_taunt()** (10 connections) — `server/commands/combat_taunt.py`
- **_get_uuid_mapping()** (10 connections) — `server/services/combat_service_npc.py`
- **UUID** (10 connections)
- **_resolve_taunt_combat_and_participant()** (9 connections) — `server/commands/combat_taunt.py`
- **get_combat_id_for_npc_via_mapping()** (9 connections) — `server/services/combat_service_npc.py`
- **_validate_taunt_target()** (8 connections) — `server/commands/combat_taunt.py`
- **_fallback_find_combat_id_for_npc()** (8 connections) — `server/services/combat_service_npc.py`
- **get_participant_current_room()** (8 connections) — `server/services/combat_service_npc.py`
- **sync_npc_participant_dp_after_spell_damage()** (8 connections) — `server/services/combat_service_npc.py`
- **test_run_handle_taunt_success_queues_the_taunt_as_the_rounds_action()** (8 connections) — `server/tests/unit/commands/test_combat_taunt.py`
- **DataProviderProtocol** (7 connections) — `server/services/combat_service_npc.py`
- **UUIDMappingProtocol** (7 connections) — `server/services/combat_service_npc.py`
- **get_combat_by_participant()** (7 connections) — `server/services/combat_service_npc.py`
- **get_npc_participant_current_room()** (7 connections) — `server/services/combat_service_npc.py`
- *... and 109 more nodes in this community*

## Relationships

- [CombatParticipant](CombatParticipant.md) (33 shared connections)
- [CombatService](CombatService.md) (17 shared connections)
- [TargetMatch](TargetMatch.md) (11 shared connections)
- [models/combat.py](models-combat.py.md) (8 shared connections)
- [test_utility_threat.py](test_utility_threat.py.md) (5 shared connections)
- [test_combat_flee_helpers.py](test_combat_flee_helpers.py.md) (4 shared connections)
- [combat_assist.py](combat_assist.py.md) (4 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (4 shared connections)
- [spell_effects_internal.py](spell_effects_internal.py.md) (3 shared connections)
- [test_combat_handler.py](test_combat_handler.py.md) (2 shared connections)
- [NPCCombatIntegrationService](NPCCombatIntegrationService.md) (2 shared connections)
- [command_error](command_error.md) (2 shared connections)

## Source Files

- `server/commands/combat_app_protocols.py`
- `server/commands/combat_taunt.py`
- `server/services/combat_service_npc.py`
- `server/tests/unit/commands/test_combat_taunt.py`
- `server/tests/unit/services/test_combat_service_npc_helpers.py`

## Audit Trail

- EXTRACTED: 305 (88%)
- INFERRED: 43 (12%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*