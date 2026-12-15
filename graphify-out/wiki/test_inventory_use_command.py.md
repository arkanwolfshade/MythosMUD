# test_inventory_use_command.py

> 96 nodes

## Key Concepts

- **test_inventory_use_command.py** (31 connections) — `server/tests/unit/commands/test_inventory_use_command.py`
- **inventory_use_command.py** (28 connections) — `server/commands/inventory_use_command.py`
- **test_item_effects.py** (22 connections) — `server/tests/unit/game/items/test_item_effects.py`
- **item_effects.py** (19 connections) — `server/game/items/item_effects.py`
- **FakePlayer** (17 connections) — `server/tests/unit/commands/test_inventory_use_command.py`
- **EffectProbe** (16 connections) — `server/tests/unit/commands/test_inventory_use_command.py`
- **_use()** (16 connections) — `server/tests/unit/commands/test_inventory_use_command.py`
- **handle_use_command()** (15 connections) — `server/commands/inventory_use_command.py`
- **MonkeyPatch** (12 connections)
- **SimpleNamespace** (12 connections)
- **ItemEffectResult** (11 connections) — `server/game/items/item_effects.py`
- **ItemUseContext** (10 connections) — `server/game/items/item_effects.py`
- **test_a_catatonic_player_cannot_use_an_item_that_does_not_restore_lcd()** (10 connections) — `server/tests/unit/commands/test_inventory_use_command.py`
- **test_an_item_that_does_not_restore_lcd_works_for_a_player_who_is_not_catatonic()** (10 connections) — `server/tests/unit/commands/test_inventory_use_command.py`
- **_prototype()** (10 connections) — `server/tests/unit/game/items/test_item_effects.py`
- **asyncio** (10 connections)
- **find_effect()** (9 connections) — `server/game/items/item_effects.py`
- **_stack()** (9 connections) — `server/tests/unit/commands/test_inventory_use_command.py`
- **test_a_catatonic_player_can_use_an_item_that_restores_lcd()** (9 connections) — `server/tests/unit/commands/test_inventory_use_command.py`
- **test_a_failed_save_keeps_the_item_but_the_effect_stands()** (9 connections) — `server/tests/unit/commands/test_inventory_use_command.py`
- **test_a_refused_effect_keeps_the_item()** (9 connections) — `server/tests/unit/commands/test_inventory_use_command.py`
- **test_unresolvable_selectors_report_what_is_missing()** (9 connections) — `server/tests/unit/commands/test_inventory_use_command.py`
- **test_use_decrements_a_stack_and_reports_to_player_and_room()** (9 connections) — `server/tests/unit/commands/test_inventory_use_command.py`
- **_resolve_usable_or_error()** (8 connections) — `server/commands/inventory_use_command.py`
- **_lucidity_recovery()** (8 connections) — `server/game/items/item_effects.py`
- *... and 71 more nodes in this community*

## Relationships

- [install_player_registry](install_player_registry.md) (6 shared connections)
- [test_lucidity_recovery_commands.py](test_lucidity_recovery_commands.py.md) (5 shared connections)
- [inventory_equip_command.py](inventory_equip_command.py.md) (5 shared connections)
- [test_active_lucidity_service.py](test_active_lucidity_service.py.md) (4 shared connections)
- [ItemPrototypeModel](ItemPrototypeModel.md) (4 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (3 shared connections)
- [emit_inventory_updated](emit_inventory_updated.md) (3 shared connections)
- [test_equipment_helpers.py](test_equipment_helpers.py.md) (3 shared connections)
- [inventory_command_helpers.py](inventory_command_helpers.py.md) (2 shared connections)
- [test_catatonia_state.py](test_catatonia_state.py.md) (2 shared connections)
- [.container](container.md) (2 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (2 shared connections)

## Source Files

- `server/commands/inventory_command_helpers.py`
- `server/commands/inventory_use_command.py`
- `server/game/items/item_effects.py`
- `server/tests/unit/commands/test_inventory_use_command.py`
- `server/tests/unit/game/items/test_item_effects.py`

## Audit Trail

- EXTRACTED: 276 (97%)
- INFERRED: 9 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*