# resolve_weapon_attack_from_equipped

> 70 nodes

## Key Concepts

- **PrototypeRegistry** (58 connections) — `server/game/items/prototype_registry.py`
- **prototype_registry.py** (28 connections) — `server/game/items/prototype_registry.py`
- **resolve_weapon_attack_from_equipped()** (25 connections) — `server/game/weapons.py`
- **PrototypeRegistryError** (23 connections) — `server/game/items/prototype_registry.py`
- **test_weapons.py** (18 connections) — `server/tests/unit/game/test_weapons.py`
- **weapons.py** (17 connections) — `server/game/weapons.py`
- **test_prototype_registry.py** (17 connections) — `server/tests/unit/game/items/test_prototype_registry.py`
- **test_combat_weapon_resolution.py** (12 connections) — `server/tests/integration/test_combat_weapon_resolution.py`
- **WeaponAttackInfo** (9 connections) — `server/game/weapons.py`
- **validate_prototypes.py** (8 connections) — `server/scripts/validate_prototypes.py`
- **_prototype_from_equipped_stack()** (6 connections) — `server/game/weapons.py`
- **test_resolve_weapon_attack_from_equipped_weapon_returns_info_in_range()** (6 connections) — `server/tests/unit/game/test_weapons.py`
- **.get()** (5 connections) — `server/game/items/prototype_registry.py`
- **_make_prototype()** (5 connections) — `server/tests/unit/game/items/test_prototype_registry.py`
- **test_resolve_weapon_attack_from_equipped_empty_damage_types_uses_physical()** (5 connections) — `server/tests/unit/game/test_weapons.py`
- **test_resolve_weapon_attack_from_equipped_no_weapon_metadata_returns_none()** (5 connections) — `server/tests/unit/game/test_weapons.py`
- **test_resolve_weapon_attack_from_equipped_registry_error_returns_none()** (5 connections) — `server/tests/unit/game/test_weapons.py`
- **test_resolve_weapon_attack_from_equipped_weapon_missing_min_max_returns_none()** (5 connections) — `server/tests/unit/game/test_weapons.py`
- **test_resolve_weapon_attack_from_equipped_weapon_with_modifier()** (5 connections) — `server/tests/unit/game/test_weapons.py`
- **Path** (5 connections)
- **main()** (4 connections) — `server/scripts/validate_prototypes.py`
- **registry_with_switchblade()** (4 connections) — `server/tests/integration/test_combat_weapon_resolution.py`
- **switchblade_prototype()** (4 connections) — `server/tests/integration/test_combat_weapon_resolution.py`
- **test_weapon_resolution_switchblade_damage_in_range()** (4 connections) — `server/tests/integration/test_combat_weapon_resolution.py`
- **test_load_from_path_missing_directory()** (4 connections) — `server/tests/unit/game/items/test_prototype_registry.py`
- *... and 45 more nodes in this community*

## Relationships

- [ItemPrototypeModel](ItemPrototypeModel.md) (22 shared connections)
- [test_room_furniture_loader.py](test_room_furniture_loader.py.md) (10 shared connections)
- [item_factory.py](item_factory.py.md) (9 shared connections)
- [combat_turn_participant_actions.py](combat_turn_participant_actions.py.md) (7 shared connections)
- [room_furniture_loader.py](room_furniture_loader.py.md) (6 shared connections)
- [.load_from_path](load_from_path.md) (6 shared connections)
- [test_inventory_command_prototype.py](test_inventory_command_prototype.py.md) (6 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (6 shared connections)
- [ItemFactory](ItemFactory.md) (5 shared connections)
- [NpcDisposition](NpcDisposition.md) (3 shared connections)
- [TestMonitoringEndpoints](TestMonitoringEndpoints.md) (1 shared connections)
- [MonitoringDashboard](MonitoringDashboard.md) (1 shared connections)

## Source Files

- `server/game/items/prototype_registry.py`
- `server/game/weapons.py`
- `server/scripts/validate_prototypes.py`
- `server/tests/integration/test_combat_weapon_resolution.py`
- `server/tests/unit/game/items/test_prototype_registry.py`
- `server/tests/unit/game/test_weapons.py`

## Audit Trail

- EXTRACTED: 180 (80%)
- INFERRED: 46 (20%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*