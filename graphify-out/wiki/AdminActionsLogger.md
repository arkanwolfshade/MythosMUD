# AdminActionsLogger

> 71 nodes

## Key Concepts

- **AdminActionsLogger** (30 connections) — `server/structured_logging/admin_actions_logger.py`
- **validate_admin_permission()** (22 connections) — `server/commands/admin_permission_utils.py`
- **test_admin_actions_logger.py** (21 connections) — `server/tests/unit/structured_logging/test_admin_actions_logger.py`
- **get_admin_actions_logger()** (20 connections) — `server/structured_logging/admin_actions_logger.py`
- **admin_actions_logger.py** (20 connections) — `server/structured_logging/admin_actions_logger.py`
- **test_admin_permission_utils.py** (11 connections) — `server/tests/unit/commands/test_admin_permission_utils.py`
- **admin_permission_utils.py** (10 connections) — `server/commands/admin_permission_utils.py`
- **._log_entry()** (8 connections) — `server/structured_logging/admin_actions_logger.py`
- **Any** (8 connections)
- **_read_log_entries()** (7 connections) — `server/tests/unit/structured_logging/test_admin_actions_logger.py`
- **._read_actions_from_file()** (6 connections) — `server/structured_logging/admin_actions_logger.py`
- **asyncio** (6 connections)
- **Path** (6 connections)
- **._get_log_file_path()** (5 connections) — `server/structured_logging/admin_actions_logger.py`
- **.get_recent_actions()** (5 connections) — `server/structured_logging/admin_actions_logger.py`
- **.__init__()** (5 connections) — `server/structured_logging/admin_actions_logger.py`
- **.log_teleport_action()** (5 connections) — `server/structured_logging/admin_actions_logger.py`
- **TeleportActionInput** (4 connections) — `server/structured_logging/admin_actions_logger.py`
- **_BrokenAdminPlayer** (4 connections) — `server/tests/unit/commands/test_admin_permission_utils.py`
- **._action_entry_matches_filters()** (4 connections) — `server/structured_logging/admin_actions_logger.py`
- **.get_teleport_statistics()** (4 connections) — `server/structured_logging/admin_actions_logger.py`
- **.log_admin_command()** (4 connections) — `server/structured_logging/admin_actions_logger.py`
- **.log_permission_check()** (4 connections) — `server/structured_logging/admin_actions_logger.py`
- **test_validate_admin_permission_attribute_error()** (4 connections) — `server/tests/unit/commands/test_admin_permission_utils.py`
- **test_validate_admin_permission_logs_secondary_failure()** (4 connections) — `server/tests/unit/commands/test_admin_permission_utils.py`
- *... and 46 more nodes in this community*

## Relationships

- [admin_teleport_commands.py](admin_teleport_commands.py.md) (9 shared connections)
- [test_goto_helpers.py](test_goto_helpers.py.md) (7 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (7 shared connections)
- [test_admin_summon_command.py](test_admin_summon_command.py.md) (6 shared connections)
- [admin_global_mute_commands.py](admin_global_mute_commands.py.md) (3 shared connections)
- [admin_setstat_support.py](admin_setstat_support.py.md) (3 shared connections)
- [admin_teleport_utils.py](admin_teleport_utils.py.md) (3 shared connections)
- [test_admin_setlucidity_command.py](test_admin_setlucidity_command.py.md) (2 shared connections)
- [test_admin_teleport_commands.py](test_admin_teleport_commands.py.md) (1 shared connections)
- [AttributeError](AttributeError.md) (1 shared connections)
- [object](object.md) (1 shared connections)
- [command_service.py](command_service.py.md) (1 shared connections)

## Source Files

- `server/commands/admin_permission_utils.py`
- `server/structured_logging/admin_actions_logger.py`
- `server/tests/unit/commands/test_admin_permission_utils.py`
- `server/tests/unit/structured_logging/test_admin_actions_logger.py`

## Audit Trail

- EXTRACTED: 168 (92%)
- INFERRED: 14 (8%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*