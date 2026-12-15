# CombatService

> God node · 209 connections · `server/services/combat_service.py`

**Community:** [CombatService](CombatService.md)

## Connections by Relation

### calls
- _make_service() `EXTRACTED`
- _attach_combat_service() `EXTRACTED`
- service_fixture() `EXTRACTED`
- ._create_combat_service_with_nats() `EXTRACTED`
- .__init__() `EXTRACTED`
- ._init_combat_service() `EXTRACTED`
- test_a_new_combat_service_has_no_skill_service_until_one_is_linked() `EXTRACTED`

### contains
- combat_service.py `EXTRACTED`

### imports
- [server/dependencies.py](server-dependencies.py.md) `EXTRACTED`
- [combat_turn_participant_actions.py](combat_turn_participant_actions.py.md) `EXTRACTED`
- spell_effects.py `EXTRACTED`
- [lifespan_startup.py](lifespan_startup.py.md) `EXTRACTED`
- npc_combat_integration_service.py `EXTRACTED`
- spell_effects_heal.py `EXTRACTED`
- [test_combat_service.py](test_combat_service.py.md) `EXTRACTED`
- combat_handler.py `EXTRACTED`
- magic_service.py `EXTRACTED`
- [test_combat_npc_disengage.py](test_combat_npc_disengage.py.md) `EXTRACTED`
- bundles/combat.py `EXTRACTED`
- combat_service_start.py `EXTRACTED`
- combat_service_attack.py `EXTRACTED`
- [combat_service_npc.py](combat_service_npc.py.md) `EXTRACTED`
- test_idle_movement_combat_gate.py `EXTRACTED`
- [combat_assist.py](combat_assist.py.md) `EXTRACTED`
- combat_taunt.py `EXTRACTED`
- combat_protect_action.py `EXTRACTED`
- [test_combat_player_dp.py](test_combat_player_dp.py.md) `EXTRACTED`
- combat_loader.py `EXTRACTED`

### method
- .check_involuntary_flee() `EXTRACTED`
- .__init__() `EXTRACTED`
- .validate_melee_or_end_combat() `EXTRACTED`
- .finalize_attack_result() `EXTRACTED`
- .validate_and_get_combat_participants() `EXTRACTED`
- .handle_attack_events_and_xp() `EXTRACTED`
- .apply_damage_and_check_involuntary_flee() `EXTRACTED`
- .auto_progression_enabled() `EXTRACTED`
- .turn_interval_seconds() `EXTRACTED`
- .start_combat() `EXTRACTED`
- .end_combat_if_npc_died() `EXTRACTED`
- .get_combat() `EXTRACTED`
- .get_combat_by_participant() `EXTRACTED`
- .validate_melee_location() `EXTRACTED`
- .apply_attack_damage() `EXTRACTED`
- .handle_target_state_changes() `EXTRACTED`
- .award_xp_to_player() `EXTRACTED`
- .process_attack() `EXTRACTED`
- .register_joined_participant() `EXTRACTED`
- .join_combat() `EXTRACTED`

### rationale_for
- Service for managing combat instances and state. `EXTRACTED`

### references
- .__init__() `EXTRACTED`
- .__init__() `EXTRACTED`
- .get_combat_service() `EXTRACTED`
- .combat_service() `EXTRACTED`
- .__init__() `EXTRACTED`
- .get_combat_service() `EXTRACTED`
- .combat_service() `EXTRACTED`
- .combat_service() `EXTRACTED`
- .combat_service() `EXTRACTED`
- .combat_service() `EXTRACTED`
- .get_combat_service() `EXTRACTED`

### uses
- [NPCCombatIntegrationService](NPCCombatIntegrationService.md) `INFERRED`
- [CombatTurnProcessor](CombatTurnProcessor.md) `INFERRED`
- [SpellEffects](SpellEffects.md) `INFERRED`
- [CombatCommandHandler](CombatCommandHandler.md) `INFERRED`
- CombatAttackHandler `INFERRED`
- CombatBundle `INFERRED`
- [_MagicServiceCore](_MagicServiceCore.md) `INFERRED`
- TauntCommandHandler `INFERRED`
- AssistCommandHandler `INFERRED`
- run_heal_effect() `INFERRED`
- SpellEffectsDeps `INFERRED`
- [SpellTargetingService](SpellTargetingService.md) `INFERRED`
- [CombatDeathHandler](CombatDeathHandler.md) `INFERRED`
- resolve_protect_action() `INFERRED`
- resolve_taunt_action() `INFERRED`
- [_NPCCombatIntegrationValidationDeps](_NPCCombatIntegrationValidationDeps.md) `INFERRED`
- Fight `INFERRED`
- intercept_for_guard() `INFERRED`
- [_NPCCombatIntegrationDeps](_NPCCombatIntegrationDeps.md) `INFERRED`
- process_player_turn() `INFERRED`

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*