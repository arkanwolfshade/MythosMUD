# inventory_equip_command.py

> 64 nodes

## Key Concepts

- **inventory_equip_command.py** (40 connections) — `server/commands/inventory_equip_command.py`
- **test_inventory_equip_command.py** (40 connections) — `server/tests/unit/commands/test_inventory_equip_command.py`
- **inventory_commands.py** (32 connections) — `server/commands/inventory_commands.py`
- **resolve_state_and_player()** (23 connections) — `server/commands/inventory_command_helpers.py`
- **inventory_command_contracts.py** (16 connections) — `server/commands/inventory_command_contracts.py`
- **handle_equip_command()** (15 connections) — `server/commands/inventory_equip_command.py`
- **_registry_runtime()** (14 connections) — `server/tests/unit/commands/test_inventory_equip_command.py`
- **_equip_run_mutation()** (12 connections) — `server/commands/inventory_equip_command.py`
- **EquipCommandWork** (10 connections) — `server/commands/inventory_equip_command.py`
- **_equip_success_payload()** (10 connections) — `server/commands/inventory_equip_command.py`
- **EquipCommandRuntime** (9 connections) — `server/commands/inventory_equip_command.py`
- **_equip_resolve_work()** (9 connections) — `server/commands/inventory_equip_command.py`
- **_sample_work()** (9 connections) — `server/tests/unit/commands/test_inventory_equip_command.py`
- **asyncio** (9 connections)
- **_equip_target_slot_or_error()** (8 connections) — `server/commands/inventory_equip_command.py`
- **_sample_runtime()** (8 connections) — `server/tests/unit/commands/test_inventory_equip_command.py`
- **test_equip_run_mutation_commits_the_swap()** (8 connections) — `server/tests/unit/commands/test_inventory_equip_command.py`
- **CommandResponse** (8 connections)
- **_equip_apply_swap()** (7 connections) — `server/commands/inventory_equip_command.py`
- **_equip_try_inventory_swap()** (7 connections) — `server/commands/inventory_equip_command.py`
- **test_equip_run_mutation_failed_save_rolls_back()** (7 connections) — `server/tests/unit/commands/test_inventory_equip_command.py`
- **test_equip_run_mutation_suppressed()** (7 connections) — `server/tests/unit/commands/test_inventory_equip_command.py`
- **RoomDropManager** (6 connections) — `server/commands/inventory_command_contracts.py`
- **EquipCommandInventoryStep** (6 connections) — `server/commands/inventory_equip_command.py`
- **_stateful_player()** (6 connections) — `server/tests/unit/commands/test_inventory_equip_command.py`
- *... and 39 more nodes in this community*

## Relationships

- [command_result_text](command_result_text.md) (18 shared connections)
- [test_equipment_helpers.py](test_equipment_helpers.py.md) (15 shared connections)
- [inventory_command_helpers.py](inventory_command_helpers.py.md) (14 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (12 shared connections)
- [install_player_registry](install_player_registry.md) (9 shared connections)
- [InventoryService](InventoryService.md) (7 shared connections)
- [inventory_drop_command.py](inventory_drop_command.py.md) (5 shared connections)
- [test_inventory_use_command.py](test_inventory_use_command.py.md) (5 shared connections)
- [bank_commands.py](bank_commands.py.md) (4 shared connections)
- [test_alias_commands.py](test_alias_commands.py.md) (4 shared connections)
- [command_error](command_error.md) (4 shared connections)
- [emit_inventory_updated](emit_inventory_updated.md) (3 shared connections)

## Source Files

- `server/commands/inventory_command_contracts.py`
- `server/commands/inventory_command_helpers.py`
- `server/commands/inventory_commands.py`
- `server/commands/inventory_equip_command.py`
- `server/tests/unit/commands/test_inventory_equip_command.py`

## Audit Trail

- EXTRACTED: 261 (97%)
- INFERRED: 8 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*