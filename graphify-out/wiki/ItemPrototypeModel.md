# ItemPrototypeModel

> 33 nodes

## Key Concepts

- **ItemPrototypeModel** (47 connections) — `server/game/items/models.py`
- **items/models.py** (18 connections) — `server/game/items/models.py`
- **test_item_prototype_models.py** (13 connections) — `server/tests/unit/game/items/test_item_prototype_models.py`
- **_valid_payload()** (9 connections) — `server/tests/unit/game/items/test_item_prototype_models.py`
- **constants.py** (8 connections) — `server/game/items/constants.py`
- **field_validator** (5 connections)
- **.validate_effect_components()** (4 connections) — `server/game/items/models.py`
- **.validate_flags()** (4 connections) — `server/game/items/models.py`
- **.validate_item_type()** (4 connections) — `server/game/items/models.py`
- **.validate_wear_slots()** (4 connections) — `server/game/items/models.py`
- **.validate_tags()** (3 connections) — `server/game/items/models.py`
- **.all()** (3 connections) — `server/game/items/prototype_registry.py`
- **.find_by_tag()** (3 connections) — `server/game/items/prototype_registry.py`
- **test_item_prototype_accepts_valid_flags()** (3 connections) — `server/tests/unit/game/items/test_item_prototype_models.py`
- **test_item_prototype_accepts_valid_wear_slots()** (3 connections) — `server/tests/unit/game/items/test_item_prototype_models.py`
- **test_item_prototype_normalizes_effect_components_and_tags()** (3 connections) — `server/tests/unit/game/items/test_item_prototype_models.py`
- **test_item_prototype_rejects_empty_effect_components()** (3 connections) — `server/tests/unit/game/items/test_item_prototype_models.py`
- **test_item_prototype_rejects_invalid_flags()** (3 connections) — `server/tests/unit/game/items/test_item_prototype_models.py`
- **test_item_prototype_rejects_invalid_item_type()** (3 connections) — `server/tests/unit/game/items/test_item_prototype_models.py`
- **test_item_prototype_rejects_invalid_wear_slots()** (3 connections) — `server/tests/unit/game/items/test_item_prototype_models.py`
- **test_item_prototype_valid_minimal()** (3 connections) — `server/tests/unit/game/items/test_item_prototype_models.py`
- **BaseModel** (1 connections)
- **Constants supporting item prototype validation. These enumerations anchor the…** (1 connections) — `server/game/items/constants.py`
- **Pydantic models for item prototype validation. This module defines the…** (1 connections) — `server/game/items/models.py`
- **Validate and normalize effect components. Args: value: The list of effect…** (1 connections) — `server/game/items/models.py`
- *... and 8 more nodes in this community*

## Relationships

- [resolve_weapon_attack_from_equipped](resolve_weapon_attack_from_equipped.md) (22 shared connections)
- [items/catalog_dml.py](items-catalog_dml.py.md) (5 shared connections)
- [ValueError](ValueError.md) (4 shared connections)
- [test_inventory_use_command.py](test_inventory_use_command.py.md) (4 shared connections)
- [room_furniture_loader.py](room_furniture_loader.py.md) (3 shared connections)
- [test_room_furniture_loader.py](test_room_furniture_loader.py.md) (3 shared connections)
- [ItemFactory](ItemFactory.md) (3 shared connections)
- [.load_from_path](load_from_path.md) (2 shared connections)
- [item_factory.py](item_factory.py.md) (2 shared connections)
- [test_first_exposure.py](test_first_exposure.py.md) (1 shared connections)
- [test_container_transfers.py](test_container_transfers.py.md) (1 shared connections)
- [test_player_presence_tracker.py](test_player_presence_tracker.py.md) (1 shared connections)

## Source Files

- `server/game/items/constants.py`
- `server/game/items/models.py`
- `server/game/items/prototype_registry.py`
- `server/tests/unit/game/items/test_item_prototype_models.py`

## Audit Trail

- EXTRACTED: 80 (75%)
- INFERRED: 27 (25%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*