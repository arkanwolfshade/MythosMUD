# test_command_validation.py

> 33 nodes

## Key Concepts

- **test_command_validation.py** (23 connections) — `server/tests/unit/commands/test_command_validation.py`
- **catatonia_check.py** (22 connections) — `server/command_handler/catatonia_check.py`
- **check_catatonia_block()** (17 connections) — `server/command_handler/catatonia_check.py`
- **catatonia_state.py** (14 connections) — `server/services/catatonia_state.py`
- **is_catatonic_lucidity()** (12 connections) — `server/services/catatonia_state.py`
- **_check_catatonia_database()** (9 connections) — `server/command_handler/catatonia_check.py`
- **_check_catatonia_registry()** (9 connections) — `server/command_handler/catatonia_check.py`
- **_query_lucidity_record()** (9 connections) — `server/command_handler/catatonia_check.py`
- **_load_player_for_catatonia_check()** (8 connections) — `server/command_handler/catatonia_check.py`
- **_registry_player_id_value()** (7 connections) — `server/command_handler/catatonia_check.py`
- **UUID** (6 connections)
- **_PersistenceGetPlayerByName** (5 connections) — `server/command_handler/catatonia_check.py`
- **_CatatoniaLookup** (4 connections) — `server/services/catatonia_state.py`
- **_convert_player_id_to_uuid()** (4 connections) — `server/command_handler/catatonia_check.py`
- **.is_catatonic()** (3 connections) — `server/services/catatonia_state.py`
- **UUID** (3 connections)
- **CommandExecutionRequest** (2 connections)
- **.get_player_by_name()** (1 connections) — `server/command_handler/catatonia_check.py`
- **Protocol** (1 connections)
- **Protocol** (1 connections)
- **Catatonia Checking Logic for MythosMUD. This module handles checking whether a…** (1 connections) — `server/command_handler/catatonia_check.py`
- **Check catatonia status via database.** (1 connections) — `server/command_handler/catatonia_check.py`
- **Convert player_id to UUID, returning None if conversion fails.** (1 connections) — `server/command_handler/catatonia_check.py`
- **Determine whether to block command execution due to catatonia. A catatonic…** (1 connections) — `server/command_handler/catatonia_check.py`
- **Minimal persistence surface used by catatonia load path.** (1 connections) — `server/command_handler/catatonia_check.py`
- *... and 8 more nodes in this community*

## Relationships

- [asyncio](asyncio.md) (22 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (7 shared connections)
- [command_handler_unified.py](command_handler_unified.py.md) (6 shared connections)
- [test_catatonia_state.py](test_catatonia_state.py.md) (4 shared connections)
- [_check_all_command_blocks](_check_all_command_blocks.md) (3 shared connections)
- [_prepare_command_for_processing](_prepare_command_for_processing.md) (3 shared connections)
- [admin_setstat_command.py](admin_setstat_command.py.md) (2 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)
- [test_inventory_use_command.py](test_inventory_use_command.py.md) (2 shared connections)
- [logout_commands.py](logout_commands.py.md) (1 shared connections)
- [inventory_command_helpers.py](inventory_command_helpers.py.md) (1 shared connections)
- [command_parser.py](command_parser.py.md) (1 shared connections)

## Source Files

- `server/command_handler/catatonia_check.py`
- `server/services/catatonia_state.py`
- `server/tests/unit/commands/test_command_validation.py`

## Audit Trail

- EXTRACTED: 114 (98%)
- INFERRED: 2 (2%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*