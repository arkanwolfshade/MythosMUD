# NPCCombatDataProvider

> 45 nodes

## Key Concepts

- **NPCCombatDataProvider** (36 connections) — `server/services/npc_combat_data_provider.py`
- **test_npc_combat_data_provider.py** (21 connections) — `server/tests/unit/services/test_npc_combat_data_provider.py`
- **.get_npc_combat_data()** (9 connections) — `server/services/npc_combat_data_provider.py`
- **asyncio** (8 connections)
- **.get_player_combat_data()** (6 connections) — `server/services/npc_combat_data_provider.py`
- **Any** (6 connections)
- **._resolve_npc_behavior_snapshot()** (5 connections) — `server/services/npc_combat_data_provider.py`
- **.get_npc_definition()** (4 connections) — `server/services/npc_combat_data_provider.py`
- **.get_npc_instance()** (4 connections) — `server/services/npc_combat_data_provider.py`
- **._resolve_npc_combat_stats()** (4 connections) — `server/services/npc_combat_data_provider.py`
- **test_get_npc_combat_data_reads_aggression_level_from_catalog_or_int()** (4 connections) — `server/tests/unit/services/test_npc_combat_data_provider.py`
- **.__init__()** (3 connections) — `server/services/npc_combat_data_provider.py`
- **test_get_npc_combat_data_reads_static_corruption_trait()** (3 connections) — `server/tests/unit/services/test_npc_combat_data_provider.py`
- **test_get_npc_definition_from_persistence()** (3 connections) — `server/tests/unit/services/test_npc_combat_data_provider.py`
- **test_get_player_combat_data()** (3 connections) — `server/tests/unit/services/test_npc_combat_data_provider.py`
- **test_get_player_combat_data_missing_player()** (3 connections) — `server/tests/unit/services/test_npc_combat_data_provider.py`
- **test_get_player_combat_data_reads_live_corruption()** (3 connections) — `server/tests/unit/services/test_npc_combat_data_provider.py`
- **test_get_player_name_found()** (3 connections) — `server/tests/unit/services/test_npc_combat_data_provider.py`
- **test_get_player_name_unknown()** (3 connections) — `server/tests/unit/services/test_npc_combat_data_provider.py`
- **test_get_player_room_id_found()** (3 connections) — `server/tests/unit/services/test_npc_combat_data_provider.py`
- **test_get_player_room_id_invalid_uuid()** (3 connections) — `server/tests/unit/services/test_npc_combat_data_provider.py`
- **UUID** (3 connections)
- **.get_player_name()** (2 connections) — `server/services/npc_combat_data_provider.py`
- **.get_player_room_id()** (2 connections) — `server/services/npc_combat_data_provider.py`
- **persistence()** (2 connections) — `server/tests/unit/services/test_npc_combat_data_provider.py`
- *... and 20 more nodes in this community*

## Relationships

- [enhanced_logging_config.py](enhanced_logging_config.py.md) (5 shared connections)
- [models/combat.py](models-combat.py.md) (5 shared connections)
- [test_aggression.py](test_aggression.py.md) (3 shared connections)
- [NpcDisposition](NpcDisposition.md) (2 shared connections)
- [NPCCombatMemory](NPCCombatMemory.md) (2 shared connections)
- [_NPCCombatIntegrationValidationDeps](_NPCCombatIntegrationValidationDeps.md) (2 shared connections)
- [command_error](command_error.md) (2 shared connections)
- [resolve_npc_attack_damage](resolve_npc_attack_damage.md) (1 shared connections)
- [ValueError](ValueError.md) (1 shared connections)

## Source Files

- `server/services/npc_combat_data_provider.py`
- `server/tests/unit/services/test_npc_combat_data_provider.py`

## Audit Trail

- EXTRACTED: 84 (87%)
- INFERRED: 13 (13%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*