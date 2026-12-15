# AuditLogger

> 56 nodes

## Key Concepts

- **AuditLogger** (17 connections) — `server/utils/audit_logger.py`
- **audit_logger.py** (17 connections) — `server/utils/audit_logger.py`
- **test_audit_logger.py** (16 connections) — `server/tests/unit/utils/test_audit_logger.py`
- **_logger()** (13 connections) — `server/tests/unit/utils/test_audit_logger.py`
- **._write_entry()** (10 connections) — `server/utils/audit_logger.py`
- **._entries_from_log_file()** (7 connections) — `server/utils/audit_logger.py`
- **._matching_entry_from_line()** (6 connections) — `server/utils/audit_logger.py`
- **JsonMap** (6 connections)
- **.get_recent_entries()** (5 connections) — `server/utils/audit_logger.py`
- **ContainerInteractionEvent** (4 connections) — `server/utils/audit_logger.py`
- **._get_log_file_path()** (4 connections) — `server/utils/audit_logger.py`
- **.get_statistics()** (4 connections) — `server/utils/audit_logger.py`
- **.__init__()** (4 connections) — `server/utils/audit_logger.py`
- **_json_map_from_line()** (4 connections) — `server/utils/audit_logger.py`
- **test_audit_logger_get_recent_entries()** (3 connections) — `server/tests/unit/utils/test_audit_logger.py`
- **test_audit_logger_get_recent_entries_filters_and_bad_lines()** (3 connections) — `server/tests/unit/utils/test_audit_logger.py`
- **test_audit_logger_get_statistics()** (3 connections) — `server/tests/unit/utils/test_audit_logger.py`
- **test_audit_logger_init()** (3 connections) — `server/tests/unit/utils/test_audit_logger.py`
- **test_audit_logger_log_command()** (3 connections) — `server/tests/unit/utils/test_audit_logger.py`
- **test_audit_logger_log_container_interaction()** (3 connections) — `server/tests/unit/utils/test_audit_logger.py`
- **test_audit_logger_log_permission_change()** (3 connections) — `server/tests/unit/utils/test_audit_logger.py`
- **test_audit_logger_log_player_action()** (3 connections) — `server/tests/unit/utils/test_audit_logger.py`
- **.log_alias_expansion()** (3 connections) — `server/utils/audit_logger.py`
- **.log_command()** (3 connections) — `server/utils/audit_logger.py`
- **.log_container_interaction()** (3 connections) — `server/utils/audit_logger.py`
- *... and 31 more nodes in this community*

## Relationships

- [enhanced_logging_config.py](enhanced_logging_config.py.md) (5 shared connections)
- [ContainerServiceError](ContainerServiceError.md) (3 shared connections)
- [ValueError](ValueError.md) (1 shared connections)
- [AliasGraph](AliasGraph.md) (1 shared connections)
- [test_security_validator.py](test_security_validator.py.md) (1 shared connections)
- [command_handler_unified.py](command_handler_unified.py.md) (1 shared connections)
- [InventoryService](InventoryService.md) (1 shared connections)

## Source Files

- `server/tests/unit/utils/test_audit_logger.py`
- `server/utils/audit_logger.py`

## Audit Trail

- EXTRACTED: 103 (99%)
- INFERRED: 1 (1%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*