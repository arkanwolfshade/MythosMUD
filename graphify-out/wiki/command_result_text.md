# command_result_text

> 73 nodes

## Key Concepts

- **command_result_text()** (53 connections) — `server/tests/unit/commands/inventory_commands_test_support.py`
- **PickupTestWiring** (26 connections) — `server/tests/unit/commands/inventory_commands_test_support.py`
- **test_inventory_commands.py** (22 connections) — `server/tests/unit/commands/test_inventory_commands.py`
- **test_inventory_commands_pickup.py** (20 connections) — `server/tests/unit/commands/test_inventory_commands_pickup.py`
- **handle_pickup_command()** (16 connections) — `server/commands/inventory_pickup_command.py`
- **asyncio** (15 connections)
- **inventory_commands_test_support.py** (14 connections) — `server/tests/unit/commands/inventory_commands_test_support.py`
- **_pickup()** (11 connections) — `server/tests/unit/commands/test_inventory_commands_pickup.py`
- **test_handle_pickup_command()** (9 connections) — `server/tests/unit/commands/test_inventory_commands_pickup.py`
- **test_handle_pickup_command_inventory_capacity_error()** (8 connections) — `server/tests/unit/commands/test_inventory_commands_pickup.py`
- **test_handle_pickup_command_save_failure_restores_the_drop_and_rolls_back()** (8 connections) — `server/tests/unit/commands/test_inventory_commands_pickup.py`
- **asyncio** (8 connections)
- **MonkeyPatch** (8 connections)
- **sample_floor_item_stack()** (7 connections) — `server/tests/unit/commands/inventory_commands_test_support.py`
- **test_handle_pickup_command_emits_inventory_updated()** (7 connections) — `server/tests/unit/commands/test_inventory_commands_pickup.py`
- **test_handle_drop_command_broadcasts_room_event_after_persist()** (7 connections) — `server/tests/unit/commands/test_inventory_commands.py`
- **test_handle_drop_command_no_target()** (7 connections) — `server/tests/unit/commands/test_inventory_commands.py`
- **test_handle_equip_command_no_target()** (7 connections) — `server/tests/unit/commands/test_inventory_commands.py`
- **test_handle_unequip_command_no_target()** (7 connections) — `server/tests/unit/commands/test_inventory_commands.py`
- **test_handle_pickup_command_invalid_index()** (6 connections) — `server/tests/unit/commands/test_inventory_commands_pickup.py`
- **test_handle_pickup_command_no_room_manager()** (6 connections) — `server/tests/unit/commands/test_inventory_commands_pickup.py`
- **test_handle_pickup_command_no_target()** (6 connections) — `server/tests/unit/commands/test_inventory_commands_pickup.py`
- **test_handle_pickup_command_search_term_not_found()** (6 connections) — `server/tests/unit/commands/test_inventory_commands_pickup.py`
- **test_handle_drop_command()** (6 connections) — `server/tests/unit/commands/test_inventory_commands.py`
- **test_handle_drop_command_emits_inventory_updated()** (6 connections) — `server/tests/unit/commands/test_inventory_commands.py`
- *... and 48 more nodes in this community*

## Relationships

- [inventory_equip_command.py](inventory_equip_command.py.md) (18 shared connections)
- [inventory_command_helpers.py](inventory_command_helpers.py.md) (16 shared connections)
- [install_player_registry](install_player_registry.md) (15 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (14 shared connections)
- [bank_commands.py](bank_commands.py.md) (12 shared connections)
- [inventory_drop_command.py](inventory_drop_command.py.md) (4 shared connections)
- [InventoryService](InventoryService.md) (3 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (3 shared connections)

## Source Files

- `server/commands/inventory_pickup_command.py`
- `server/tests/unit/commands/inventory_commands_test_support.py`
- `server/tests/unit/commands/test_inventory_commands.py`
- `server/tests/unit/commands/test_inventory_commands_pickup.py`

## Audit Trail

- EXTRACTED: 209 (89%)
- INFERRED: 25 (11%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*