# admin_setstat_command.py

> 85 nodes

## Key Concepts

- **admin_setstat_command.py** (41 connections) — `server/commands/admin_setstat_command.py`
- **player_registry()** (39 connections) — `server/commands/inventory_command_helpers.py`
- **_handle_admin_set_stat_command()** (31 connections) — `server/commands/admin_setstat_command.py`
- **test_admin_setstat_command.py** (23 connections) — `server/tests/unit/commands/test_admin_setstat_command.py`
- **asyncio** (16 connections)
- **_apply_stat_change_and_build_result()** (12 connections) — `server/commands/admin_setstat_command.py`
- **test_admin_setstat_command_context.py** (11 connections) — `server/tests/unit/commands/test_admin_setstat_command_context.py`
- **_apply_lucidity_via_service()** (10 connections) — `server/commands/admin_setstat_command.py`
- **_apply_corruption_via_service()** (8 connections) — `server/commands/admin_setstat_command.py`
- **_notify_player_stat_change()** (8 connections) — `server/commands/admin_setstat_command.py`
- **_finish_occult_stat_change()** (7 connections) — `server/commands/admin_setstat_command.py`
- **_make_all_stat_types_harness()** (7 connections) — `server/tests/unit/commands/test_admin_setstat_command.py`
- **test_handle_admin_set_stat_writes_any_other_stat_through_the_player_registry()** (7 connections) — `server/tests/unit/commands/test_admin_setstat_command.py`
- **AdminSetStatApplyContext** (7 connections)
- **asyncio** (7 connections)
- **_execute_admin_set_stat()** (6 connections) — `server/commands/admin_setstat_command.py`
- **_get_catatonia_registry_from_app()** (6 connections) — `server/commands/admin_setstat_command.py`
- **test_notify_player_stat_change_dp_attaches_posture_message()** (6 connections) — `server/tests/unit/commands/test_admin_setstat_command_context.py`
- **test_handle_admin_set_stat_command_success_all_stat_types()** (6 connections) — `server/tests/unit/commands/test_admin_setstat_command.py`
- **test_handle_admin_set_stat_dp_writes_through_the_player_registry()** (6 connections) — `server/tests/unit/commands/test_admin_setstat_command.py`
- **_resolve_admin_id()** (5 connections) — `server/commands/admin_setstat_command.py`
- **test_handle_admin_set_stat_command_logging()** (5 connections) — `server/tests/unit/commands/test_admin_setstat_command_context.py`
- **test_handle_admin_set_stat_command_dp_above_maximum()** (5 connections) — `server/tests/unit/commands/test_admin_setstat_command.py`
- **test_handle_admin_set_stat_command_mp_above_maximum()** (5 connections) — `server/tests/unit/commands/test_admin_setstat_command.py`
- **test_handle_admin_set_stat_corruption_routes_through_service()** (5 connections) — `server/tests/unit/commands/test_admin_setstat_command.py`
- *... and 60 more nodes in this community*

## Relationships

- [test_admin_setlucidity_command.py](test_admin_setlucidity_command.py.md) (6 shared connections)
- [rescue_commands.py](rescue_commands.py.md) (6 shared connections)
- [LucidityService](LucidityService.md) (5 shared connections)
- [lucidity_registry](lucidity_registry.md) (5 shared connections)
- [test_message_category_invariants.py](test_message_category_invariants.py.md) (4 shared connections)
- [test_follow_commands_registry.py](test_follow_commands_registry.py.md) (4 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (3 shared connections)
- [PlayerMpService](PlayerMpService.md) (3 shared connections)
- [command_service.py](command_service.py.md) (3 shared connections)
- [object](object.md) (3 shared connections)
- [CorruptionService](CorruptionService.md) (2 shared connections)
- [CatatoniaObserverProtocol](CatatoniaObserverProtocol.md) (2 shared connections)

## Source Files

- `server/commands/admin_setstat_command.py`
- `server/commands/inventory_command_helpers.py`
- `server/tests/unit/commands/test_admin_setstat_command.py`
- `server/tests/unit/commands/test_admin_setstat_command_context.py`

## Audit Trail

- EXTRACTED: 237 (98%)
- INFERRED: 4 (2%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*