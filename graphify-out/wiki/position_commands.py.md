# position_commands.py

> 47 nodes

## Key Concepts

- **position_commands.py** (25 connections) — `server/commands/position_commands.py`
- **.state()** (19 connections) — `server/commands/shutdown_sequence.py`
- **test_position_commands.py** (16 connections) — `server/tests/unit/commands/test_position_commands.py`
- **_handle_position_change()** (11 connections) — `server/commands/position_commands.py`
- **SupportsPlayerPersistence** (10 connections) — `server/services/player_position_service.py`
- **_get_position_command_services()** (10 connections) — `server/commands/position_commands.py`
- **handle_stand_command()** (10 connections) — `server/commands/position_commands.py`
- **handle_lie_command()** (9 connections) — `server/commands/position_commands.py`
- **handle_sit_command()** (9 connections) — `server/commands/position_commands.py`
- **SupportsConnectionManager** (8 connections) — `server/services/player_position_service.py`
- **_get_position_player_registry()** (8 connections) — `server/commands/position_commands.py`
- **_interrupt_rest_for_posture()** (7 connections) — `server/commands/position_commands.py`
- **test_posture_change_interrupts_rest_countdown()** (7 connections) — `server/tests/unit/commands/test_position_commands.py`
- **asyncio** (7 connections)
- **test_sit_does_not_interrupt_rest_countdown()** (6 connections) — `server/tests/unit/commands/test_position_commands.py`
- **Request** (6 connections)
- **.__init__()** (5 connections) — `server/services/player_position_service.py`
- **_position_service()** (4 connections) — `server/tests/unit/commands/test_position_commands.py`
- **_resting_setup()** (4 connections) — `server/tests/unit/commands/test_position_commands.py`
- **test_handle_lie_command()** (4 connections) — `server/tests/unit/commands/test_position_commands.py`
- **test_handle_sit_command()** (4 connections) — `server/tests/unit/commands/test_position_commands.py`
- **test_handle_stand_already_standing_still_sends_player_update()** (4 connections) — `server/tests/unit/commands/test_position_commands.py`
- **test_handle_stand_command()** (4 connections) — `server/tests/unit/commands/test_position_commands.py`
- **AliasStorage** (4 connections)
- **_RestingSetup** (3 connections) — `server/tests/unit/commands/test_position_commands.py`
- *... and 22 more nodes in this community*

## Relationships

- [MovementService](MovementService.md) (12 shared connections)
- [test_alias_commands.py](test_alias_commands.py.md) (8 shared connections)
- [test_rest_command.py](test_rest_command.py.md) (6 shared connections)
- [logout_commands.py](logout_commands.py.md) (3 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (3 shared connections)
- [.container](container.md) (2 shared connections)
- [test_shutdown_sequence.py](test_shutdown_sequence.py.md) (2 shared connections)
- [test_admin_setlucidity_command.py](test_admin_setlucidity_command.py.md) (2 shared connections)
- [test_communication_commands_flows.py](test_communication_commands_flows.py.md) (2 shared connections)
- [rescue_commands.py](rescue_commands.py.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [test_follow_commands_registry.py](test_follow_commands_registry.py.md) (1 shared connections)

## Source Files

- `server/commands/position_commands.py`
- `server/commands/shutdown_sequence.py`
- `server/services/player_position_service.py`
- `server/tests/unit/commands/test_position_commands.py`

## Audit Trail

- EXTRACTED: 117 (81%)
- INFERRED: 27 (19%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*