# .state

> 19 nodes

## Key Concepts

- **.state()** (16 connections) — `server/realtime/connection_state_machine.py`
- **handle_time_command()** (14 connections) — `server/commands/time_commands.py`
- **_websocket_unified_command_result()** (9 connections) — `server/realtime/websocket_handler_commands.py`
- **test_time_commands.py** (8 connections) — `server/tests/unit/commands/test_time_commands.py`
- **asyncio** (5 connections)
- **test_handle_time_command_holiday_service_error()** (4 connections) — `server/tests/unit/commands/test_time_commands.py`
- **test_handle_time_command_no_holiday_service()** (4 connections) — `server/tests/unit/commands/test_time_commands.py`
- **test_handle_time_command_no_holidays()** (4 connections) — `server/tests/unit/commands/test_time_commands.py`
- **test_handle_time_command_success()** (4 connections) — `server/tests/unit/commands/test_time_commands.py`
- **test_handle_time_command_with_holidays()** (4 connections) — `server/tests/unit/commands/test_time_commands.py`
- **Test handle_time_command() includes active holidays.** (2 connections) — `server/tests/unit/commands/test_time_commands.py`
- **Any** (1 connections)
- **Handle the time command, exposing the current Mythos time and active holidays.** (1 connections) — `server/commands/time_commands.py`
- **Current FSM state as a single State. Uses python-statemachine 3.x configuration…** (1 connections) — `server/realtime/connection_state_machine.py`
- **Build request context, run process_command_unified, attach room_state when…** (1 connections) — `server/realtime/websocket_handler_commands.py`
- **Unit tests for time command handlers. Tests the time command functionality.** (1 connections) — `server/tests/unit/commands/test_time_commands.py`
- **Test handle_time_command() handles holiday service errors.** (1 connections) — `server/tests/unit/commands/test_time_commands.py`
- **Test handle_time_command() handles missing holiday service.** (1 connections) — `server/tests/unit/commands/test_time_commands.py`
- **Test handle_time_command() returns time information.** (1 connections) — `server/tests/unit/commands/test_time_commands.py`

## Relationships

- [MythosTickScheduler](MythosTickScheduler.md) (3 shared connections)
- [command_error](command_error.md) (3 shared connections)
- [test_who_commands.py](test_who_commands.py.md) (1 shared connections)
- [test_alias_commands.py](test_alias_commands.py.md) (1 shared connections)
- [.on_enter_state](on_enter_state.md) (1 shared connections)
- [NATSConnectionStateMachine](NATSConnectionStateMachine.md) (1 shared connections)
- [command_guards.py](command_guards.py.md) (1 shared connections)
- [processing.py](processing.py.md) (1 shared connections)
- [admin_global_mute_commands.py](admin_global_mute_commands.py.md) (1 shared connections)
- [test_admin_summon_command.py](test_admin_summon_command.py.md) (1 shared connections)
- [.state](state.md) (1 shared connections)
- [test_inventory_command_prototype.py](test_inventory_command_prototype.py.md) (1 shared connections)

## Source Files

- `server/commands/time_commands.py`
- `server/realtime/connection_state_machine.py`
- `server/realtime/websocket_handler_commands.py`
- `server/tests/unit/commands/test_time_commands.py`

## Audit Trail

- EXTRACTED: 40 (74%)
- INFERRED: 14 (26%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*