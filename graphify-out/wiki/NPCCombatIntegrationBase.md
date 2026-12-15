# NPCCombatIntegrationBase

> 50 nodes

## Key Concepts

- **NPCCombatIntegrationBase** (26 connections) — `server/npc/combat_integration_base.py`
- **combat_integration_base.py** (22 connections) — `server/npc/combat_integration_base.py`
- **._perform_direct_npc_attack()** (10 connections) — `server/npc/combat_integration_base.py`
- **.apply_combat_effects()** (8 connections) — `server/npc/combat_integration_base.py`
- **._player_view()** (8 connections) — `server/npc/combat_integration_base.py`
- **._handle_npc_attack_core()** (7 connections) — `server/npc/combat_integration_base.py`
- **._apply_player_combat_effects()** (6 connections) — `server/npc/combat_integration_base.py`
- **._convert_target_id_to_uuid()** (6 connections) — `server/npc/combat_integration_base.py`
- **_resolve_npc_combat_service_raw()** (6 connections) — `server/npc/combat_integration_base.py`
- **._is_target_in_login_grace_period()** (5 connections) — `server/npc/combat_integration_base.py`
- **._get_target_stats()** (4 connections) — `server/npc/combat_integration_base.py`
- **._handle_attribute_error()** (4 connections) — `server/npc/combat_integration_base.py`
- **._handle_unexpected_error()** (4 connections) — `server/npc/combat_integration_base.py`
- **._handle_validation_error()** (4 connections) — `server/npc/combat_integration_base.py`
- **._is_target_incapacitated()** (4 connections) — `server/npc/combat_integration_base.py`
- **._try_delegate_npc_attack_to_combat_service()** (4 connections) — `server/npc/combat_integration_base.py`
- **._apply_mental_effects()** (3 connections) — `server/npc/combat_integration_base.py`
- **.calculate_damage()** (3 connections) — `server/npc/combat_integration_base.py`
- **._get_npc_stats()** (3 connections) — `server/npc/combat_integration_base.py`
- **.handle_npc_attack()** (3 connections) — `server/npc/combat_integration_base.py`
- **._publish_attack_event()** (3 connections) — `server/npc/combat_integration_base.py`
- **._publish_npc_attack_to_nats()** (3 connections) — `server/npc/combat_integration_base.py`
- **._publish_player_dp_updated_after_npc_damage()** (3 connections) — `server/npc/combat_integration_base.py`
- **UUID** (3 connections)
- **test_resolve_npc_combat_service_from_container()** (2 connections) — `server/tests/unit/npc/test_combat_integration_base.py`
- *... and 25 more nodes in this community*

## Relationships

- [NPCCombatIntegration](NPCCombatIntegration.md) (6 shared connections)
- [is_player_in_login_grace_period](is_player_in_login_grace_period.md) (4 shared connections)
- [GameMechanicsService](GameMechanicsService.md) (3 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (3 shared connections)
- [ValidationError](ValidationError.md) (2 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)
- [AttributeError](AttributeError.md) (1 shared connections)
- [.container](container.md) (1 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (1 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [event_types.py](event_types.py.md) (1 shared connections)
- [DatabaseError](DatabaseError.md) (1 shared connections)

## Source Files

- `server/npc/combat_integration_base.py`
- `server/tests/unit/npc/test_combat_integration_base.py`

## Audit Trail

- EXTRACTED: 103 (99%)
- INFERRED: 1 (1%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*