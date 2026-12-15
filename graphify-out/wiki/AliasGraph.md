# AliasGraph

> 54 nodes

## Key Concepts

- **AliasGraph** (22 connections) — `server/utils/alias_graph.py`
- **alias_expansion.py** (19 connections) — `server/command_handler/alias_expansion.py`
- **test_alias_expansion.py** (17 connections) — `server/tests/unit/commands/test_alias_expansion.py`
- **test_alias_graph.py** (11 connections) — `server/tests/unit/utils/test_alias_graph.py`
- **alias_graph.py** (9 connections) — `server/utils/alias_graph.py`
- **handle_expanded_command()** (8 connections) — `server/command_handler/alias_expansion.py`
- **check_alias_safety()** (7 connections) — `server/command_handler/alias_expansion.py`
- **validate_expanded_command()** (7 connections) — `server/command_handler/alias_expansion.py`
- **test_alias_graph_build_graph()** (5 connections) — `server/tests/unit/utils/test_alias_graph.py`
- **test_alias_graph_clear()** (5 connections) — `server/tests/unit/utils/test_alias_graph.py`
- **test_alias_graph_detect_cycle_no_cycle()** (5 connections) — `server/tests/unit/utils/test_alias_graph.py`
- **test_alias_graph_get_expansion_depth()** (5 connections) — `server/tests/unit/utils/test_alias_graph.py`
- **test_alias_graph_is_safe_to_expand()** (5 connections) — `server/tests/unit/utils/test_alias_graph.py`
- **asyncio** (5 connections)
- **asyncio** (5 connections)
- **test_check_alias_safety_cycle_detected()** (4 connections) — `server/tests/unit/commands/test_alias_expansion.py`
- **test_check_alias_safety_depth_too_deep()** (4 connections) — `server/tests/unit/commands/test_alias_expansion.py`
- **test_check_alias_safety_ok()** (4 connections) — `server/tests/unit/commands/test_alias_expansion.py`
- **test_handle_expanded_command_depth_limit()** (4 connections) — `server/tests/unit/commands/test_alias_expansion.py`
- **test_alias_graph_init()** (4 connections) — `server/tests/unit/utils/test_alias_graph.py`
- **test_handle_expanded_command_delegates()** (3 connections) — `server/tests/unit/commands/test_alias_expansion.py`
- **.build_graph()** (3 connections) — `server/utils/alias_graph.py`
- **.detect_cycle()** (3 connections) — `server/utils/alias_graph.py`
- **._extract_alias_references()** (3 connections) — `server/utils/alias_graph.py`
- **.__init__()** (3 connections) — `server/utils/alias_graph.py`
- *... and 29 more nodes in this community*

## Relationships

- [command_error](command_error.md) (10 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (4 shared connections)
- [test_security_validator.py](test_security_validator.py.md) (3 shared connections)
- [MessageCategory](MessageCategory.md) (3 shared connections)
- [test_alias_storage.py](test_alias_storage.py.md) (3 shared connections)
- [processing.py](processing.py.md) (2 shared connections)
- [_prepare_command_for_processing](_prepare_command_for_processing.md) (2 shared connections)
- [.state](state.md) (2 shared connections)
- [AuditLogger](AuditLogger.md) (1 shared connections)

## Source Files

- `server/command_handler/alias_expansion.py`
- `server/tests/unit/commands/test_alias_expansion.py`
- `server/tests/unit/utils/test_alias_graph.py`
- `server/utils/alias_graph.py`

## Audit Trail

- EXTRACTED: 103 (87%)
- INFERRED: 15 (13%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*