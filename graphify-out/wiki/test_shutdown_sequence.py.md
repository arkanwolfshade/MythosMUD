# test_shutdown_sequence.py

> 76 nodes

## Key Concepts

- **test_shutdown_sequence.py** (30 connections) — `server/tests/unit/commands/test_shutdown_sequence.py`
- **shutdown_sequence.py** (23 connections) — `server/commands/shutdown_sequence.py`
- **execute_shutdown_sequence()** (16 connections) — `server/commands/shutdown_sequence.py`
- **_ShutdownApp** (15 connections) — `server/tests/unit/commands/test_shutdown_sequence.py`
- **_ShutdownAppState** (15 connections) — `server/tests/unit/commands/test_shutdown_sequence.py`
- **asyncio** (14 connections)
- **test_persist_all_players_logs_a_failed_write_and_returns()** (10 connections) — `server/tests/unit/commands/test_shutdown_sequence.py`
- **_Registry** (9 connections) — `server/tests/unit/commands/test_shutdown_sequence.py`
- **test_execute_shutdown_sequence_non_os_error_still_terminates()** (9 connections) — `server/tests/unit/commands/test_shutdown_sequence.py`
- **_despawn_all_npcs()** (8 connections) — `server/commands/shutdown_sequence.py`
- **_disconnect_all_players()** (8 connections) — `server/commands/shutdown_sequence.py`
- **_persist_all_players()** (8 connections) — `server/commands/shutdown_sequence.py`
- **test_execute_shutdown_sequence_happy_path()** (8 connections) — `server/tests/unit/commands/test_shutdown_sequence.py`
- **test_persist_all_players_flushes_the_registry()** (8 connections) — `server/tests/unit/commands/test_shutdown_sequence.py`
- **_cancel_background_tasks()** (7 connections) — `server/commands/shutdown_sequence.py`
- **test_despawn_all_npcs_via_app_state_fallback()** (7 connections) — `server/tests/unit/commands/test_shutdown_sequence.py`
- **test_persist_all_players_without_container_or_registry_is_skipped()** (7 connections) — `server/tests/unit/commands/test_shutdown_sequence.py`
- **_ConnectionManager** (6 connections) — `server/commands/shutdown_sequence.py`
- **_PlayerShutdownApp** (6 connections) — `server/commands/shutdown_sequence.py`
- **_cleanup_connection_manager()** (6 connections) — `server/commands/shutdown_sequence.py`
- **_disconnect_nats_service()** (6 connections) — `server/commands/shutdown_sequence.py`
- **_stop_nats_message_handler()** (6 connections) — `server/commands/shutdown_sequence.py`
- **test_cancel_background_tasks_timeout()** (6 connections) — `server/tests/unit/commands/test_shutdown_sequence.py`
- **test_cancel_background_tasks_unregisters_shutdown_task()** (6 connections) — `server/tests/unit/commands/test_shutdown_sequence.py`
- **test_cleanup_connection_manager_missing()** (6 connections) — `server/tests/unit/commands/test_shutdown_sequence.py`
- *... and 51 more nodes in this community*

## Relationships

- [DatabaseError](DatabaseError.md) (4 shared connections)
- [test_admin_shutdown_command.py](test_admin_shutdown_command.py.md) (3 shared connections)
- [test_shutdown_process_termination.py](test_shutdown_process_termination.py.md) (3 shared connections)
- [look_command.py](look_command.py.md) (2 shared connections)
- [position_commands.py](position_commands.py.md) (2 shared connections)
- [.container](container.md) (2 shared connections)
- [object](object.md) (2 shared connections)
- [test_message_category_invariants.py](test_message_category_invariants.py.md) (1 shared connections)
- [disengage](disengage.md) (1 shared connections)
- [AttributeError](AttributeError.md) (1 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)

## Source Files

- `server/commands/shutdown_sequence.py`
- `server/tests/unit/commands/test_shutdown_sequence.py`

## Audit Trail

- EXTRACTED: 180 (94%)
- INFERRED: 12 (6%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*