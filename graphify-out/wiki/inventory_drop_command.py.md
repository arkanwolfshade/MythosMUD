# inventory_drop_command.py

> 36 nodes

## Key Concepts

- **inventory_drop_command.py** (25 connections) — `server/commands/inventory_drop_command.py`
- **handle_drop_command()** (13 connections) — `server/commands/inventory_drop_command.py`
- **clone_inventory()** (12 connections) — `server/commands/inventory_command_helpers.py`
- **_drop_resolve_stack_or_error()** (9 connections) — `server/commands/inventory_drop_command.py`
- **test_inventory_commands_persistence_helpers.py** (8 connections) — `server/tests/unit/commands/test_inventory_commands_persistence_helpers.py`
- **get_room_manager()** (7 connections) — `server/commands/inventory_command_helpers.py`
- **CommandResponse** (7 connections)
- **_drop_finish_after_persist()** (6 connections) — `server/commands/inventory_drop_command.py`
- **_drop_parsed_quantity_or_error()** (6 connections) — `server/commands/inventory_drop_command.py`
- **_drop_quantity_bounds_or_error()** (4 connections) — `server/commands/inventory_drop_command.py`
- **_drop_slot_index_or_error()** (4 connections) — `server/commands/inventory_drop_command.py`
- **mock_player()** (4 connections) — `server/tests/unit/commands/test_inventory_commands_persistence_helpers.py`
- **_drop_quantity_or_error()** (3 connections) — `server/commands/inventory_drop_command.py`
- **test_clone_inventory()** (3 connections) — `server/tests/unit/commands/test_inventory_commands_more_helpers.py`
- **mock_persistence()** (3 connections) — `server/tests/unit/commands/test_inventory_commands_persistence_helpers.py`
- **test_clone_inventory()** (3 connections) — `server/tests/unit/commands/test_inventory_commands_persistence_helpers.py`
- **test_clone_inventory()** (3 connections) — `server/tests/unit/commands/test_inventory_helpers_extended.py`
- **_inventory_rows_after_drop()** (2 connections) — `server/commands/inventory_drop_command.py`
- **fixture** (2 connections)
- **_DropResolved** (1 connections)
- **AliasStorage** (1 connections)
- **RoomDropManager** (1 connections)
- **Get room manager from connection manager, returning (room_manager, error).** (1 connections) — `server/commands/inventory_command_helpers.py`
- **Clone player inventory for rollback purposes.** (1 connections) — `server/commands/inventory_command_helpers.py`
- **Drop command: move an inventory stack to the room floor.** (1 connections) — `server/commands/inventory_drop_command.py`
- *... and 11 more nodes in this community*

## Relationships

- [inventory_command_helpers.py](inventory_command_helpers.py.md) (9 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (8 shared connections)
- [inventory_equip_command.py](inventory_equip_command.py.md) (5 shared connections)
- [test_inventory_helpers_extended.py](test_inventory_helpers_extended.py.md) (4 shared connections)
- [command_result_text](command_result_text.md) (4 shared connections)
- [emit_inventory_updated](emit_inventory_updated.md) (3 shared connections)
- [install_player_registry](install_player_registry.md) (2 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (2 shared connections)
- [test_alias_storage.py](test_alias_storage.py.md) (1 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [command_error](command_error.md) (1 shared connections)
- [test_aggression.py](test_aggression.py.md) (1 shared connections)

## Source Files

- `server/commands/inventory_command_helpers.py`
- `server/commands/inventory_drop_command.py`
- `server/tests/unit/commands/test_inventory_commands_more_helpers.py`
- `server/tests/unit/commands/test_inventory_commands_persistence_helpers.py`
- `server/tests/unit/commands/test_inventory_helpers_extended.py`

## Audit Trail

- EXTRACTED: 86 (95%)
- INFERRED: 5 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*