# test_player_schema_converter_weapon.py

> 65 nodes

## Key Concepts

- **test_player_schema_converter_weapon.py** (23 connections) — `server/tests/unit/game/test_player_schema_converter_weapon.py`
- **PlayerSchemaConverter** (19 connections) — `server/game/player_schema_converter.py`
- **_weapon_from_prototype_registry()** (13 connections) — `server/game/player_schema_converter.py`
- **_inventory_item_with_weapon()** (11 connections) — `server/game/player_schema_converter.py`
- **.create_player_read_from_object()** (10 connections) — `server/game/player_schema_converter.py`
- **Any** (10 connections)
- **.create_player_read_from_dict()** (9 connections) — `server/game/player_schema_converter.py`
- **.convert_player_to_schema()** (8 connections) — `server/game/player_schema_converter.py`
- **_StubRegistry** (7 connections) — `server/tests/unit/game/test_player_schema_converter_weapon.py`
- **.get_position_state()** (6 connections) — `server/game/player_schema_converter.py`
- **.item_prototype_registry()** (5 connections) — `server/commands/combat_handler.py`
- **.check_player_combat_state()** (4 connections) — `server/game/player_schema_converter.py`
- **.compute_derived_stats_fields()** (4 connections) — `server/game/player_schema_converter.py`
- **.get_profession_details()** (4 connections) — `server/game/player_schema_converter.py`
- **test_create_player_read_from_object_enriches_inventory_weapon()** (4 connections) — `server/tests/unit/game/test_player_schema_converter_weapon.py`
- **test_weapon_from_prototype_registry_parses_real_catalog_shape()** (4 connections) — `server/tests/unit/game/test_player_schema_converter_weapon.py`
- **test_weapon_from_prototype_registry_still_returns_none_on_bad_modelled_keys()** (4 connections) — `server/tests/unit/game/test_player_schema_converter_weapon.py`
- **test_player_schema_converter_mp.py** (4 connections) — `server/tests/unit/game/test_player_schema_converter_mp.py`
- **_Prototype** (3 connections) — `server/tests/unit/game/test_player_schema_converter_weapon.py`
- **.__init__()** (3 connections) — `server/game/player_schema_converter.py`
- **.get()** (3 connections) — `server/tests/unit/game/test_player_schema_converter_weapon.py`
- **test_inventory_item_with_weapon_minimal_dict()** (3 connections) — `server/tests/unit/game/test_player_schema_converter_weapon.py`
- **test_inventory_item_with_weapon_uses_prototype_id_for_lookup()** (3 connections) — `server/tests/unit/game/test_player_schema_converter_weapon.py`
- **test_inventory_item_with_weapon_with_registry_weapon()** (3 connections) — `server/tests/unit/game/test_player_schema_converter_weapon.py`
- **test_weapon_from_prototype_registry_empty_prototype_id_returns_none()** (3 connections) — `server/tests/unit/game/test_player_schema_converter_weapon.py`
- *... and 40 more nodes in this community*

## Relationships

- [player_snapshot.py](player_snapshot.py.md) (10 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (5 shared connections)
- [CombatCommandHandler](CombatCommandHandler.md) (2 shared connections)
- [StatusEffect](StatusEffect.md) (2 shared connections)
- [Stats](Stats.md) (2 shared connections)
- [player_service.py](player_service.py.md) (1 shared connections)
- [container_endpoints_basic.py](container_endpoints_basic.py.md) (1 shared connections)
- [resolve_weapon_attack_from_equipped](resolve_weapon_attack_from_equipped.md) (1 shared connections)

## Source Files

- `server/commands/combat_handler.py`
- `server/game/player_schema_converter.py`
- `server/tests/fixtures/shared/weapon_metadata.py`
- `server/tests/unit/game/test_player_schema_converter_mp.py`
- `server/tests/unit/game/test_player_schema_converter_weapon.py`

## Audit Trail

- EXTRACTED: 117 (95%)
- INFERRED: 6 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*