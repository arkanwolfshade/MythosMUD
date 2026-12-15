# ValidationError

> 200 nodes

## Key Concepts

- **ValidationError** (336 connections) — `server/exceptions.py`
- **InventoryCommandFactory** (98 connections) — `server/utils/command_factories_inventory.py`
- **test_command_factories_inventory.py** (70 connections) — `server/tests/unit/utils/test_command_factories_inventory.py`
- **test_command_factories_inventory_helpers.py** (22 connections) — `server/tests/unit/utils/test_command_factories_inventory_helpers.py`
- **.create_get_command()** (20 connections) — `server/utils/command_factories_inventory.py`
- **.create_pickup_command()** (19 connections) — `server/utils/command_factories_inventory.py`
- **.create_put_command()** (19 connections) — `server/utils/command_factories_inventory.py`
- **command_factories_inventory.py** (17 connections) — `server/utils/command_factories_inventory.py`
- **.create_equip_command()** (16 connections) — `server/utils/command_factories_inventory.py`
- **.create_unequip_command()** (14 connections) — `server/utils/command_factories_inventory.py`
- **.create_drop_command()** (9 connections) — `server/utils/command_factories_inventory.py`
- **.create_use_command()** (7 connections) — `server/utils/command_factories_inventory.py`
- **test_create_get_command_separator_needs_both_sides()** (6 connections) — `server/tests/unit/utils/test_command_factories_inventory.py`
- **test_create_put_command_separator_needs_both_sides()** (6 connections) — `server/tests/unit/utils/test_command_factories_inventory.py`
- **test_create_use_command_rejects_missing_or_zero_selector()** (6 connections) — `server/tests/unit/utils/test_command_factories_inventory.py`
- **.create_inventory_command()** (6 connections) — `server/utils/command_factories_inventory.py`
- **_pop_trailing_quantity()** (6 connections) — `server/utils/command_factories_inventory.py`
- **_split_item_container()** (6 connections) — `server/utils/command_factories_inventory.py`
- **parametrize** (6 connections)
- **test_create_drop_command_invalid_index()** (5 connections) — `server/tests/unit/utils/test_command_factories_inventory_helpers.py`
- **test_create_inventory_command_with_args()** (5 connections) — `server/tests/unit/utils/test_command_factories_inventory_helpers.py`
- **test_create_pickup_command_invalid_index()** (5 connections) — `server/tests/unit/utils/test_command_factories_inventory_helpers.py`
- **test_create_pickup_command_invalid_quantity()** (5 connections) — `server/tests/unit/utils/test_command_factories_inventory_helpers.py`
- **test_bank_verbs_are_registered_end_to_end()** (5 connections) — `server/tests/unit/utils/test_command_factories_inventory.py`
- **test_create_drop_command_invalid_index()** (5 connections) — `server/tests/unit/utils/test_command_factories_inventory.py`
- *... and 175 more nodes in this community*

## Relationships

- [UtilityCommandFactory](UtilityCommandFactory.md) (38 shared connections)
- [command_parser.py](command_parser.py.md) (26 shared connections)
- [DatabaseError](DatabaseError.md) (18 shared connections)
- [test_player_respawn_api.py](test_player_respawn_api.py.md) (16 shared connections)
- [CommunicationCommandFactory](CommunicationCommandFactory.md) (15 shared connections)
- [ExplorationCommandFactory](ExplorationCommandFactory.md) (15 shared connections)
- [ModerationCommandFactory](ModerationCommandFactory.md) (13 shared connections)
- [test_player_service_mutations.py](test_player_service_mutations.py.md) (11 shared connections)
- [DatabaseManager](DatabaseManager.md) (11 shared connections)
- [PlayerStateCommandFactory](PlayerStateCommandFactory.md) (11 shared connections)
- [log_and_raise](log_and_raise.md) (8 shared connections)
- [BaseCommand](BaseCommand.md) (8 shared connections)

## Source Files

- `server/exceptions.py`
- `server/tests/unit/utils/test_command_factories_inventory.py`
- `server/tests/unit/utils/test_command_factories_inventory_helpers.py`
- `server/utils/command_factories_inventory.py`

## Audit Trail

- EXTRACTED: 473 (63%)
- INFERRED: 281 (37%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*