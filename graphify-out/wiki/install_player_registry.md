# install_player_registry

> 56 nodes

## Key Concepts

- **install_player_registry()** (28 connections) — `server/tests/fixtures/shared/player_registry.py`
- **change_inventory()** (26 connections) — `server/commands/inventory_command_helpers.py`
- **RegistryHarness** (18 connections) — `server/tests/fixtures/shared/player_registry.py`
- **test_inventory_unequip_command.py** (17 connections) — `server/tests/unit/commands/test_inventory_unequip_command.py`
- **handle_unequip_command()** (16 connections) — `server/commands/inventory_unequip_command.py`
- **test_change_inventory.py** (16 connections) — `server/tests/unit/commands/test_change_inventory.py`
- **StubPlayer** (15 connections) — `server/tests/unit/commands/test_change_inventory.py`
- **_setup()** (11 connections) — `server/tests/unit/commands/test_inventory_unequip_command.py`
- **test_handle_unequip_command_emits_inventory_updated()** (8 connections) — `server/tests/unit/commands/test_inventory_unequip_command.py`
- **_as_player()** (7 connections) — `server/tests/unit/commands/test_change_inventory.py`
- **_loaded()** (7 connections) — `server/tests/unit/commands/test_change_inventory.py`
- **test_a_player_the_registry_cannot_load_gets_an_error_reply()** (7 connections) — `server/tests/unit/commands/test_change_inventory.py`
- **test_a_reply_from_the_change_aborts_without_writing()** (7 connections) — `server/tests/unit/commands/test_change_inventory.py`
- **test_an_invalid_inventory_is_refused_and_nothing_is_written()** (7 connections) — `server/tests/unit/commands/test_change_inventory.py`
- **test_the_change_sees_the_live_inventory_not_the_copy_the_command_loaded()** (7 connections) — `server/tests/unit/commands/test_change_inventory.py`
- **test_handle_unequip_command_failed_save_rolls_back()** (7 connections) — `server/tests/unit/commands/test_inventory_unequip_command.py`
- **test_handle_unequip_command_success()** (7 connections) — `server/tests/unit/commands/test_inventory_unequip_command.py`
- **_mutation_cm()** (6 connections) — `server/tests/unit/commands/test_inventory_unequip_command.py`
- **test_handle_unequip_command_mutation_suppressed()** (6 connections) — `server/tests/unit/commands/test_inventory_unequip_command.py`
- **test_handle_unequip_command_slot_validation_error()** (6 connections) — `server/tests/unit/commands/test_inventory_unequip_command.py`
- **MonkeyPatch** (6 connections)
- **_inventory_save_error()** (5 connections) — `server/commands/inventory_command_helpers.py`
- **.install_registry()** (5 connections) — `server/tests/unit/commands/inventory_commands_test_support.py`
- **_sword()** (5 connections) — `server/tests/unit/commands/test_inventory_unequip_command.py`
- **MonkeyPatch** (5 connections)
- *... and 31 more nodes in this community*

## Relationships

- [command_result_text](command_result_text.md) (15 shared connections)
- [test_equipment_helpers.py](test_equipment_helpers.py.md) (13 shared connections)
- [inventory_equip_command.py](inventory_equip_command.py.md) (9 shared connections)
- [inventory_command_helpers.py](inventory_command_helpers.py.md) (7 shared connections)
- [test_inventory_use_command.py](test_inventory_use_command.py.md) (6 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (4 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (4 shared connections)
- [inventory_drop_command.py](inventory_drop_command.py.md) (2 shared connections)
- [admin_setstat_command.py](admin_setstat_command.py.md) (1 shared connections)
- [FakeDatabase](FakeDatabase.md) (1 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (1 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (1 shared connections)

## Source Files

- `server/commands/inventory_command_helpers.py`
- `server/commands/inventory_unequip_command.py`
- `server/tests/fixtures/shared/player_registry.py`
- `server/tests/unit/commands/inventory_commands_test_support.py`
- `server/tests/unit/commands/test_change_inventory.py`
- `server/tests/unit/commands/test_inventory_unequip_command.py`

## Audit Trail

- EXTRACTED: 172 (95%)
- INFERRED: 10 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*