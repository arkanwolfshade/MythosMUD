# ground_channel.py

> 63 nodes

## Key Concepts

- **ground_channel.py** (23 connections) — `server/commands/ground_channel.py`
- **test_ground_channel.py** (23 connections) — `server/tests/unit/commands/test_ground_channel.py`
- **RescueEventRecorder** (20 connections) — `server/tests/unit/commands/ground_commands_test_support.py`
- **FakeConnectionManager** (17 connections) — `server/tests/unit/commands/ground_commands_test_support.py`
- **cancel_ground_channel()** (15 connections) — `server/commands/ground_channel.py`
- **_start()** (14 connections) — `server/tests/unit/commands/test_ground_channel.py`
- **start_ground_channel()** (13 connections) — `server/commands/ground_channel.py`
- **_FinishSpy** (10 connections) — `server/tests/unit/commands/test_ground_channel.py`
- **asyncio** (10 connections)
- **GroundChannel** (9 connections) — `server/commands/ground_channel.py`
- **is_player_grounding()** (9 connections) — `server/commands/ground_channel.py`
- **test_cancel_from_either_side_interrupts_both_and_clears_registry()** (9 connections) — `server/tests/unit/commands/test_ground_channel.py`
- **test_cancel_is_ignored_once_committing()** (9 connections) — `server/tests/unit/commands/test_ground_channel.py`
- **test_manager_without_registries_is_a_noop()** (8 connections) — `server/tests/unit/commands/test_ground_channel.py`
- **_find_channel()** (7 connections) — `server/commands/ground_channel.py`
- **_registries()** (7 connections) — `server/commands/ground_channel.py`
- **_channel_task()** (7 connections) — `server/tests/unit/commands/test_ground_channel.py`
- **test_completion_runs_finish_and_clears_registry()** (7 connections) — `server/tests/unit/commands/test_ground_channel.py`
- **test_finish_interrupted_outcome_notifies_both()** (7 connections) — `server/tests/unit/commands/test_ground_channel.py`
- **test_start_registers_channel_and_notifies_both_with_eta()** (7 connections) — `server/tests/unit/commands/test_ground_channel.py`
- **UUID** (7 connections)
- **_run_channel()** (6 connections) — `server/commands/ground_channel.py`
- **test_rescuer_cannot_channel_two_rituals()** (6 connections) — `server/tests/unit/commands/test_ground_channel.py`
- **test_resting_rescuer_cannot_start()** (6 connections) — `server/tests/unit/commands/test_ground_channel.py`
- **test_second_rescuer_for_same_target_is_rejected()** (6 connections) — `server/tests/unit/commands/test_ground_channel.py`
- *... and 38 more nodes in this community*

## Relationships

- [PlayerAggregate](PlayerAggregate.md) (6 shared connections)
- [test_ground_command_registry.py](test_ground_command_registry.py.md) (5 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (5 shared connections)
- [models/combat.py](models-combat.py.md) (2 shared connections)
- [object](object.md) (2 shared connections)
- [TaskRegistry](TaskRegistry.md) (1 shared connections)
- [test_go_command.py](test_go_command.py.md) (1 shared connections)
- [MagicCommandHandler](MagicCommandHandler.md) (1 shared connections)
- [rescue_commands.py](rescue_commands.py.md) (1 shared connections)

## Source Files

- `server/commands/ground_channel.py`
- `server/tests/unit/commands/ground_commands_test_support.py`
- `server/tests/unit/commands/test_ground_channel.py`

## Audit Trail

- EXTRACTED: 166 (92%)
- INFERRED: 14 (8%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*