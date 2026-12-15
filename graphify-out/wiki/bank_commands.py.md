# bank_commands.py

> 43 nodes

## Key Concepts

- **bank_commands.py** (27 connections) — `server/commands/bank_commands.py`
- **test_bank_commands.py** (27 connections) — `server/tests/unit/commands/test_bank_commands.py`
- **handle_withdraw_command()** (16 connections) — `server/commands/bank_commands.py`
- **handle_deposit_command()** (15 connections) — `server/commands/bank_commands.py`
- **_run()** (14 connections) — `server/tests/unit/commands/test_bank_commands.py`
- **handle_bank_command()** (13 connections) — `server/commands/bank_commands.py`
- **_bank_world()** (13 connections) — `server/tests/unit/commands/test_bank_commands.py`
- **_enter_bank()** (12 connections) — `server/commands/bank_commands.py`
- **asyncio** (10 connections)
- **test_bank_lists_numbered_stacks_with_the_slot_count()** (8 connections) — `server/tests/unit/commands/test_bank_commands.py`
- **test_withdraw_takes_the_named_stack_out_of_the_players_box()** (8 connections) — `server/tests/unit/commands/test_bank_commands.py`
- **_lamp()** (7 connections) — `server/tests/unit/commands/test_bank_commands.py`
- **test_bank_shows_an_over_filled_box_honestly()** (7 connections) — `server/tests/unit/commands/test_bank_commands.py`
- **test_deposit_into_a_full_box_leaves_the_inventory_alone()** (7 connections) — `server/tests/unit/commands/test_bank_commands.py`
- **test_deposit_moves_the_item_into_the_players_own_box()** (7 connections) — `server/tests/unit/commands/test_bank_commands.py`
- **test_every_bank_command_refuses_outside_a_bank()** (7 connections) — `server/tests/unit/commands/test_bank_commands.py`
- **test_withdraw_of_something_not_in_the_box_says_so_and_moves_nothing()** (7 connections) — `server/tests/unit/commands/test_bank_commands.py`
- **test_withdraw_surfaces_a_transfer_error()** (7 connections) — `server/tests/unit/commands/test_bank_commands.py`
- **test_bank_reports_an_empty_box()** (6 connections) — `server/tests/unit/commands/test_bank_commands.py`
- **test_deposit_of_an_item_the_player_lacks_is_reported_by_the_validator()** (6 connections) — `server/tests/unit/commands/test_bank_commands.py`
- **Bank** (5 connections) — `server/tests/unit/commands/test_bank_commands.py`
- **_BankVisit** (4 connections) — `server/commands/bank_commands.py`
- **CommandResponse** (4 connections)
- **.box_id()** (3 connections) — `server/commands/bank_commands.py`
- **_display_name()** (3 connections) — `server/commands/bank_commands.py`
- *... and 18 more nodes in this community*

## Relationships

- [command_result_text](command_result_text.md) (12 shared connections)
- [object](object.md) (7 shared connections)
- [ContainerCreateParams](ContainerCreateParams.md) (6 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (4 shared connections)
- [inventory_equip_command.py](inventory_equip_command.py.md) (4 shared connections)
- [test_alias_commands.py](test_alias_commands.py.md) (4 shared connections)
- [help_content.py](help_content.py.md) (4 shared connections)
- [emit_inventory_updated](emit_inventory_updated.md) (4 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (2 shared connections)
- [event_types.py](event_types.py.md) (2 shared connections)
- [TargetType](TargetType.md) (1 shared connections)
- [look_command.py](look_command.py.md) (1 shared connections)

## Source Files

- `server/commands/bank_commands.py`
- `server/tests/unit/commands/test_bank_commands.py`

## Audit Trail

- EXTRACTED: 139 (85%)
- INFERRED: 24 (15%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*