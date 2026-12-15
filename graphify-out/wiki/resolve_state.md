# resolve_state

> 16 nodes

## Key Concepts

- **resolve_state()** (21 connections) — `server/commands/inventory_command_helpers.py`
- **test_inventory_commands_state_helpers.py** (6 connections) — `server/tests/unit/commands/test_inventory_commands_state_helpers.py`
- **test_resolve_state_no_app()** (3 connections) — `server/tests/unit/commands/test_inventory_commands_more_helpers.py`
- **test_resolve_state_no_state()** (3 connections) — `server/tests/unit/commands/test_inventory_commands_more_helpers.py`
- **test_resolve_state_with_app()** (3 connections) — `server/tests/unit/commands/test_inventory_commands_more_helpers.py`
- **test_resolve_state_no_app()** (3 connections) — `server/tests/unit/commands/test_inventory_commands_state_helpers.py`
- **test_resolve_state_no_state()** (3 connections) — `server/tests/unit/commands/test_inventory_commands_state_helpers.py`
- **test_resolve_state_success()** (3 connections) — `server/tests/unit/commands/test_inventory_commands_state_helpers.py`
- **Resolve persistence and connection manager from request.** (1 connections) — `server/commands/inventory_command_helpers.py`
- **Test _resolve_state() extracts persistence and connection_manager from request.** (1 connections) — `server/tests/unit/commands/test_inventory_commands_more_helpers.py`
- **Test _resolve_state() returns None when request has no app.** (1 connections) — `server/tests/unit/commands/test_inventory_commands_more_helpers.py`
- **Test _resolve_state() returns None when app has no state.** (1 connections) — `server/tests/unit/commands/test_inventory_commands_more_helpers.py`
- **Unit tests for inventory command state helper functions. Tests the state…** (1 connections) — `server/tests/unit/commands/test_inventory_commands_state_helpers.py`
- **Test _resolve_state() resolves persistence and connection manager.** (1 connections) — `server/tests/unit/commands/test_inventory_commands_state_helpers.py`
- **Test _resolve_state() handles missing app.** (1 connections) — `server/tests/unit/commands/test_inventory_commands_state_helpers.py`
- **Test _resolve_state() handles missing state.** (1 connections) — `server/tests/unit/commands/test_inventory_commands_state_helpers.py`

## Relationships

- [test_inventory_helpers.py](test_inventory_helpers.py.md) (4 shared connections)
- [test_inventory_helpers_extended.py](test_inventory_helpers_extended.py.md) (4 shared connections)
- [test_admin_summon_command.py](test_admin_summon_command.py.md) (2 shared connections)
- [inventory_command_helpers.py](inventory_command_helpers.py.md) (2 shared connections)
- [logout_commands.py](logout_commands.py.md) (2 shared connections)
- [inventory_equip_command.py](inventory_equip_command.py.md) (1 shared connections)
- [position_commands.py](position_commands.py.md) (1 shared connections)
- [look_command.py](look_command.py.md) (1 shared connections)

## Source Files

- `server/commands/inventory_command_helpers.py`
- `server/tests/unit/commands/test_inventory_commands_more_helpers.py`
- `server/tests/unit/commands/test_inventory_commands_state_helpers.py`

## Audit Trail

- EXTRACTED: 31 (89%)
- INFERRED: 4 (11%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*