# models/combat.py

> 157 nodes

## Key Concepts

- **models/combat.py** (86 connections) — `server/models/combat.py`
- **CombatParticipantType** (62 connections) — `server/models/combat.py`
- **CombatParticipantData** (40 connections) — `server/services/combat_types.py`
- **combat_service_start.py** (34 connections) — `server/services/combat_service_start.py`
- **test_npc_combat_integration_join.py** (24 connections) — `server/tests/unit/services/test_npc_combat_integration_join.py`
- **.create_combat_instance()** (18 connections) — `server/services/combat_initialization.py`
- **test_combat_cleanup_handler.py** (18 connections) — `server/tests/unit/services/test_combat_cleanup_handler.py`
- **TestCombatInitializer** (17 connections) — `server/tests/unit/services/test_combat_initialization.py`
- **combat_types.py** (17 connections) — `server/services/combat_types.py`
- **combat_initialization.py** (16 connections) — `server/services/combat_initialization.py`
- **TestCombatParticipantData** (12 connections) — `server/tests/unit/services/test_combat_types.py`
- **test_combat_tracked_target.py** (11 connections) — `server/tests/unit/models/test_combat_tracked_target.py`
- **AlreadyEngagedError** (10 connections) — `server/services/combat_types.py`
- **apply_target_rest_and_grace_checks()** (10 connections) — `server/services/combat_service_start.py`
- **CombatInitializer** (9 connections) — `server/services/combat_initialization.py`
- **CombatStatus** (8 connections) — `server/models/combat.py`
- **_fight()** (8 connections) — `server/tests/unit/models/test_combat_tracked_target.py`
- **_participant()** (8 connections) — `server/tests/unit/services/test_npc_combat_integration_join.py`
- **test_attacking_an_npc_already_in_combat_joins_the_fight()** (8 connections) — `server/tests/unit/services/test_npc_combat_integration_join.py`
- **test_combat_initialization.py** (8 connections) — `server/tests/unit/services/test_combat_initialization.py`
- **.add_participant()** (7 connections) — `server/services/combat_initialization.py`
- **check_attacker_grace_period()** (7 connections) — `server/services/combat_service_start.py`
- **_fight()** (7 connections) — `server/tests/unit/services/test_npc_combat_integration_join.py`
- **test_attack_on_another_foe_is_refused_before_first_engagement_side_effects()** (7 connections) — `server/tests/unit/services/test_npc_combat_integration_join.py`
- **_build_participant()** (6 connections) — `server/services/combat_initialization.py`
- *... and 132 more nodes in this community*

## Relationships

- [CombatParticipant](CombatParticipant.md) (34 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (26 shared connections)
- [test_n_player_combat.py](test_n_player_combat.py.md) (15 shared connections)
- [SuccessLevel](SuccessLevel.md) (12 shared connections)
- [NpcDisposition](NpcDisposition.md) (11 shared connections)
- [aggro_threat.py](aggro_threat.py.md) (11 shared connections)
- [CombatService](CombatService.md) (11 shared connections)
- [combat_service_npc.py](combat_service_npc.py.md) (8 shared connections)
- [combat_turn_participant_actions.py](combat_turn_participant_actions.py.md) (7 shared connections)
- [test_nats_message_handler.py](test_nats_message_handler.py.md) (7 shared connections)
- [NPCCombatIntegrationService](NPCCombatIntegrationService.md) (7 shared connections)
- [test_combat_event_publisher.py](test_combat_event_publisher.py.md) (6 shared connections)

## Source Files

- `server/models/combat.py`
- `server/services/combat_initialization.py`
- `server/services/combat_service_start.py`
- `server/services/combat_types.py`
- `server/tests/unit/models/test_combat_tracked_target.py`
- `server/tests/unit/services/test_combat_cleanup_handler.py`
- `server/tests/unit/services/test_combat_initialization.py`
- `server/tests/unit/services/test_combat_types.py`
- `server/tests/unit/services/test_npc_combat_integration_join.py`

## Audit Trail

- EXTRACTED: 444 (93%)
- INFERRED: 35 (7%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*