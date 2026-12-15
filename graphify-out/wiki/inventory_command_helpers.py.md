# inventory_command_helpers.py

> 81 nodes

## Key Concepts

- **inventory_command_helpers.py** (67 connections) — `server/commands/inventory_command_helpers.py`
- **inventory_pickup_command.py** (34 connections) — `server/commands/inventory_pickup_command.py`
- **inventory_get_command.py** (30 connections) — `server/commands/inventory_get_command.py`
- **test_inventory_get_command.py** (30 connections) — `server/tests/unit/commands/test_inventory_get_command.py`
- **_get_from_container_path()** (17 connections) — `server/commands/inventory_get_command.py`
- **handle_get_command()** (17 connections) — `server/commands/inventory_get_command.py`
- **_handle_get_from_room()** (14 connections) — `server/commands/inventory_get_command.py`
- **asyncio** (13 connections)
- **build_and_broadcast_inventory_event()** (12 connections) — `server/commands/inventory_command_helpers.py`
- **_get_transfer_out_of_container()** (12 connections) — `server/commands/inventory_get_command.py`
- **_pickup_commit_inventory_after_floor_extract()** (12 connections) — `server/commands/inventory_pickup_command.py`
- **GetCommandRuntime** (10 connections) — `server/commands/inventory_get_command.py`
- **GetItemSpec** (10 connections) — `server/commands/inventory_get_command.py`
- **sync_collect_quests_after_inventory_save()** (10 connections) — `server/commands/inventory_command_helpers.py`
- **complete_pickup_after_floor_extract()** (10 connections) — `server/commands/inventory_pickup_command.py`
- **_pickup_resolve_floor_stack_or_error()** (8 connections) — `server/commands/inventory_pickup_command.py`
- **test_get_from_container_path_reads_persistence_items_json()** (8 connections) — `server/tests/unit/commands/test_inventory_get_command.py`
- **test_get_from_empty_container_says_item_not_there()** (8 connections) — `server/tests/unit/commands/test_inventory_get_command.py`
- **FloorPickupAfterExtract** (7 connections) — `server/commands/inventory_pickup_command.py`
- **add_pickup_to_inventory()** (7 connections) — `server/commands/inventory_command_helpers.py`
- **resolve_pickup_item_index()** (7 connections) — `server/commands/inventory_command_helpers.py`
- **_get_route_after_validation()** (7 connections) — `server/commands/inventory_get_command.py`
- **FloorPickupEnvironment** (6 connections) — `server/commands/inventory_pickup_command.py`
- **FloorPickupPayload** (6 connections) — `server/commands/inventory_pickup_command.py`
- **_pickup_broadcast_success()** (6 connections) — `server/commands/inventory_pickup_command.py`
- *... and 56 more nodes in this community*

## Relationships

- [PlayerSnapshot](PlayerSnapshot.md) (24 shared connections)
- [command_result_text](command_result_text.md) (16 shared connections)
- [inventory_equip_command.py](inventory_equip_command.py.md) (14 shared connections)
- [inventory_drop_command.py](inventory_drop_command.py.md) (9 shared connections)
- [InventoryService](InventoryService.md) (8 shared connections)
- [test_inventory_helpers_extended.py](test_inventory_helpers_extended.py.md) (8 shared connections)
- [object](object.md) (8 shared connections)
- [install_player_registry](install_player_registry.md) (7 shared connections)
- [emit_inventory_updated](emit_inventory_updated.md) (6 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (5 shared connections)
- [test_equipment_helpers.py](test_equipment_helpers.py.md) (3 shared connections)
- [test_container_helpers_inventory_find.py](test_container_helpers_inventory_find.py.md) (3 shared connections)

## Source Files

- `server/commands/inventory_command_helpers.py`
- `server/commands/inventory_get_command.py`
- `server/commands/inventory_pickup_command.py`
- `server/tests/unit/commands/test_inventory_get_command.py`

## Audit Trail

- EXTRACTED: 295 (90%)
- INFERRED: 33 (10%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*