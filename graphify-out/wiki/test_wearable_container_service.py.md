# test_wearable_container_service.py

> 143 nodes

## Key Concepts

- **test_wearable_container_service.py** (58 connections) — `server/tests/unit/services/test_wearable_container_service.py`
- **asyncio** (42 connections)
- **WearableContainerService** (31 connections) — `server/services/wearable_container_service.py`
- **wearable_container_service.py** (20 connections) — `server/services/wearable_container_service.py`
- **WearableContainerServiceError** (18 connections) — `server/services/wearable_container_service.py`
- **UUID** (14 connections)
- **Any** (9 connections)
- **_filter_container_data()** (8 connections) — `server/services/wearable_container_service.py`
- **_get_enum_value()** (8 connections) — `server/services/wearable_container_service.py`
- **._load_player_wearable_container()** (8 connections) — `server/services/wearable_container_service.py`
- **_WearablePersistence** (7 connections) — `server/services/wearable_container_service.py`
- **.handle_equip_wearable_container()** (7 connections) — `server/services/wearable_container_service.py`
- **.handle_unequip_wearable_container()** (7 connections) — `server/services/wearable_container_service.py`
- **.add_items_to_wearable_container()** (6 connections) — `server/services/wearable_container_service.py`
- **._create_equipment_container_record()** (6 connections) — `server/services/wearable_container_service.py`
- **._find_existing_equipment_container()** (6 connections) — `server/services/wearable_container_service.py`
- **._update_container_items_or_raise()** (6 connections) — `server/services/wearable_container_service.py`
- **.update_wearable_container_items()** (6 connections) — `server/services/wearable_container_service.py`
- **_persistence_row()** (6 connections) — `server/tests/unit/services/test_wearable_container_service.py`
- **test_equip_reuses_the_existing_row_found_through_metadata_json()** (6 connections) — `server/tests/unit/services/test_wearable_container_service.py`
- **test_update_items_awaits_update_container_and_raises_when_it_fails()** (6 connections) — `server/tests/unit/services/test_wearable_container_service.py`
- **_row_metadata()** (5 connections) — `server/services/wearable_container_service.py`
- **.get_wearable_containers_for_player()** (5 connections) — `server/services/wearable_container_service.py`
- **._validate_inner_container_capacity()** (5 connections) — `server/services/wearable_container_service.py`
- **test_equip_awaits_create_container_and_returns_its_id()** (5 connections) — `server/tests/unit/services/test_wearable_container_service.py`
- *... and 118 more nodes in this community*

## Relationships

- [InventoryService](InventoryService.md) (10 shared connections)
- [look_helpers.py](look_helpers.py.md) (3 shared connections)
- [test_wearable_container_persistence.py](test_wearable_container_persistence.py.md) (3 shared connections)
- [DatabaseError](DatabaseError.md) (3 shared connections)
- [ContainerComponent](ContainerComponent.md) (1 shared connections)
- [ContainerCreateParams](ContainerCreateParams.md) (1 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [log_and_raise](log_and_raise.md) (1 shared connections)

## Source Files

- `server/services/wearable_container_service.py`
- `server/tests/unit/services/test_wearable_container_service.py`

## Audit Trail

- EXTRACTED: 269 (93%)
- INFERRED: 20 (7%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*