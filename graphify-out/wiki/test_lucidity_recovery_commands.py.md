# test_lucidity_recovery_commands.py

> 80 nodes

## Key Concepts

- **test_lucidity_recovery_commands.py** (32 connections) — `server/tests/unit/commands/test_lucidity_recovery_commands.py`
- **lucidity_recovery_commands.py** (26 connections) — `server/commands/lucidity_recovery_commands.py`
- **LucidityActionOnCooldownError** (23 connections) — `server/services/active_lucidity_service.py`
- **handle_pray_command()** (20 connections) — `server/commands/lucidity_recovery_commands.py`
- **asyncio** (20 connections)
- **_perform_recovery_action()** (11 connections) — `server/commands/lucidity_recovery_commands.py`
- **handle_meditate_command()** (9 connections) — `server/commands/lucidity_recovery_commands.py`
- **_run_recovery_session()** (9 connections) — `server/commands/lucidity_recovery_commands.py`
- **Any** (9 connections)
- **handle_group_solace_command()** (8 connections) — `server/commands/lucidity_recovery_commands.py`
- **handle_therapy_command()** (7 connections) — `server/commands/lucidity_recovery_commands.py`
- **_validate_recovery_context()** (6 connections) — `server/commands/lucidity_recovery_commands.py`
- **_handle_recovery_cooldown_error()** (5 connections) — `server/commands/lucidity_recovery_commands.py`
- **test_handle_group_solace_command_unknown_action()** (5 connections) — `server/tests/unit/commands/test_lucidity_recovery_commands.py`
- **test_handle_meditate_command_cooldown()** (5 connections) — `server/tests/unit/commands/test_lucidity_recovery_commands.py`
- **test_handle_pray_command_cooldown()** (5 connections) — `server/tests/unit/commands/test_lucidity_recovery_commands.py`
- **test_handle_pray_command_cooldown_naive_datetime()** (5 connections) — `server/tests/unit/commands/test_lucidity_recovery_commands.py`
- **test_handle_pray_command_cooldown_no_cooldown_object()** (5 connections) — `server/tests/unit/commands/test_lucidity_recovery_commands.py`
- **test_handle_pray_command_cooldown_no_expiry()** (5 connections) — `server/tests/unit/commands/test_lucidity_recovery_commands.py`
- **test_handle_pray_command_unknown_action()** (5 connections) — `server/tests/unit/commands/test_lucidity_recovery_commands.py`
- **AliasStorage** (5 connections)
- **_format_cooldown_message()** (4 connections) — `server/commands/lucidity_recovery_commands.py`
- **_resolve_catatonia_observer()** (4 connections) — `server/commands/lucidity_recovery_commands.py`
- **_restore_mp_for_action()** (4 connections) — `server/commands/lucidity_recovery_commands.py`
- **test_handle_group_solace_command_delegates()** (4 connections) — `server/tests/unit/commands/test_lucidity_recovery_commands.py`
- *... and 55 more nodes in this community*

## Relationships

- [test_active_lucidity_service.py](test_active_lucidity_service.py.md) (14 shared connections)
- [test_inventory_use_command.py](test_inventory_use_command.py.md) (5 shared connections)
- [logout_commands.py](logout_commands.py.md) (3 shared connections)
- [test_scripted_actions.py](test_scripted_actions.py.md) (2 shared connections)
- [test_debrief_service.py](test_debrief_service.py.md) (2 shared connections)
- [admin_setstat_command.py](admin_setstat_command.py.md) (2 shared connections)
- [LucidityService](LucidityService.md) (2 shared connections)
- [InventoryService](InventoryService.md) (1 shared connections)
- [test_alias_storage.py](test_alias_storage.py.md) (1 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [command_parser.py](command_parser.py.md) (1 shared connections)
- [inventory_command_helpers.py](inventory_command_helpers.py.md) (1 shared connections)

## Source Files

- `server/commands/lucidity_recovery_commands.py`
- `server/services/active_lucidity_service.py`
- `server/tests/unit/commands/test_lucidity_recovery_commands.py`

## Audit Trail

- EXTRACTED: 174 (92%)
- INFERRED: 15 (8%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*