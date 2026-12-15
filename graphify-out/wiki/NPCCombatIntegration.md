# NPCCombatIntegration

> 125 nodes

## Key Concepts

- **NPCCombatIntegration** (86 connections) — `server/npc/combat_integration.py`
- **test_npc_combat_integration_class.py** (37 connections) — `server/tests/unit/npc/test_npc_combat_integration_class.py`
- **combat_integration.py** (24 connections) — `server/npc/combat_integration.py`
- **test_damage_grace_period.py** (23 connections) — `server/tests/unit/services/test_damage_grace_period.py`
- **test_combat_integration_base.py** (15 connections) — `server/tests/unit/npc/test_combat_integration_base.py`
- **._build_player_attacked_event()** (8 connections) — `server/npc/combat_integration.py`
- **._calculate_max_dp()** (6 connections) — `server/npc/combat_integration.py`
- **asyncio** (6 connections)
- **._compute_dp_update_fields()** (5 connections) — `server/npc/combat_integration.py`
- **._get_combat_event_publisher()** (5 connections) — `server/npc/combat_integration.py`
- **._get_int_stat()** (5 connections) — `server/npc/combat_integration.py`
- **._get_npc_display_name()** (5 connections) — `server/npc/combat_integration.py`
- **._publish_npc_attack_to_nats()** (5 connections) — `server/npc/combat_integration.py`
- **._publish_player_dp_updated_after_npc_damage()** (5 connections) — `server/npc/combat_integration.py`
- **test_npc_damage_blocked_during_grace_period()** (5 connections) — `server/tests/unit/services/test_damage_grace_period.py`
- **UUID** (5 connections)
- **.get_combat_stats()** (4 connections) — `server/npc/combat_integration.py`
- **._get_npc_lifecycle_manager()** (4 connections) — `server/npc/combat_integration.py`
- **._get_npc_name_from_lifecycle()** (4 connections) — `server/npc/combat_integration.py`
- **._get_player_and_stats_for_nats()** (4 connections) — `server/npc/combat_integration.py`
- **._get_player_combat_stats()** (4 connections) — `server/npc/combat_integration.py`
- **._get_player_for_dp_update()** (4 connections) — `server/npc/combat_integration.py`
- **._publish_player_dp_updated_event()** (4 connections) — `server/npc/combat_integration.py`
- **integration()** (4 connections) — `server/tests/unit/npc/test_npc_combat_integration_class.py`
- **test_get_combat_stats_npc_only_normalized()** (4 connections) — `server/tests/unit/npc/test_npc_combat_integration_class.py`
- *... and 100 more nodes in this community*

## Relationships

- [event_types.py](event_types.py.md) (6 shared connections)
- [NPCCombatIntegrationBase](NPCCombatIntegrationBase.md) (6 shared connections)
- [NPCBase](NPCBase.md) (5 shared connections)
- [SpellEffects](SpellEffects.md) (5 shared connections)
- [NPCCombatIntegrationService](NPCCombatIntegrationService.md) (4 shared connections)
- [NpcDisposition](NpcDisposition.md) (3 shared connections)
- [test_npc_combat_integration_registry.py](test_npc_combat_integration_registry.py.md) (3 shared connections)
- [is_player_in_login_grace_period](is_player_in_login_grace_period.md) (3 shared connections)
- [CombatParticipant](CombatParticipant.md) (3 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (2 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (2 shared connections)
- [DatabaseError](DatabaseError.md) (2 shared connections)

## Source Files

- `server/npc/combat_integration.py`
- `server/tests/unit/npc/test_combat_integration_base.py`
- `server/tests/unit/npc/test_npc_combat_integration_class.py`
- `server/tests/unit/services/test_damage_grace_period.py`

## Audit Trail

- EXTRACTED: 216 (82%)
- INFERRED: 48 (18%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*