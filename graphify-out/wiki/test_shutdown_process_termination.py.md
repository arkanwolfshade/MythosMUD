# test_shutdown_process_termination.py

> 30 nodes

## Key Concepts

- **test_shutdown_process_termination.py** (11 connections) — `server/tests/unit/commands/test_shutdown_process_termination.py`
- **FakeProcess** (10 connections) — `server/tests/unit/commands/test_shutdown_process_termination.py`
- **_run_terminator()** (10 connections) — `server/tests/unit/commands/test_shutdown_process_termination.py`
- **shutdown_process_termination.py** (9 connections) — `server/commands/shutdown_process_termination.py`
- **schedule_process_termination()** (7 connections) — `server/commands/shutdown_process_termination.py`
- **MonkeyPatch** (7 connections)
- **test_terminator_still_exits_when_the_reloader_cannot_be_inspected()** (6 connections) — `server/tests/unit/commands/test_shutdown_process_termination.py`
- **test_terminator_leaves_unrelated_ancestors_alone()** (5 connections) — `server/tests/unit/commands/test_shutdown_process_termination.py`
- **test_terminator_never_enumerates_other_processes()** (5 connections) — `server/tests/unit/commands/test_shutdown_process_termination.py`
- **test_schedule_process_termination_disabled_by_env()** (4 connections) — `server/tests/unit/commands/test_shutdown_process_termination.py`
- **test_schedule_process_termination_starts_thread()** (4 connections) — `server/tests/unit/commands/test_shutdown_process_termination.py`
- **test_terminator_stops_the_reloader_then_asks_uvicorn_to_exit()** (4 connections) — `server/tests/unit/commands/test_shutdown_process_termination.py`
- **_stop_reloader_ancestor()** (3 connections) — `server/commands/shutdown_process_termination.py`
- **Outcome** (2 connections) — `server/tests/unit/commands/test_shutdown_process_termination.py`
- **_is_uvicorn_reloader()** (2 connections) — `server/commands/shutdown_process_termination.py`
- **.cmdline()** (1 connections) — `server/tests/unit/commands/test_shutdown_process_termination.py`
- **.parents()** (1 connections) — `server/tests/unit/commands/test_shutdown_process_termination.py`
- **.terminate()** (1 connections) — `server/tests/unit/commands/test_shutdown_process_termination.py`
- **Exception** (1 connections)
- **parametrize** (1 connections)
- **Process termination for graceful server shutdown. Only this server's own…** (1 connections) — `server/commands/shutdown_process_termination.py`
- **Terminate the ``uvicorn --reload`` supervisor above this worker, if there is…** (1 connections) — `server/commands/shutdown_process_termination.py`
- **Schedule a graceful process exit after a short delay. Guarded by the…** (1 connections) — `server/commands/shutdown_process_termination.py`
- **Unit tests for shutdown process termination.** (1 connections) — `server/tests/unit/commands/test_shutdown_process_termination.py`
- **A uvicorn without --reload, or any other parent, is not this server's…** (1 connections) — `server/tests/unit/commands/test_shutdown_process_termination.py`
- *... and 5 more nodes in this community*

## Relationships

- [test_shutdown_sequence.py](test_shutdown_sequence.py.md) (3 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (3 shared connections)

## Source Files

- `server/commands/shutdown_process_termination.py`
- `server/tests/unit/commands/test_shutdown_process_termination.py`

## Audit Trail

- EXTRACTED: 55 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*