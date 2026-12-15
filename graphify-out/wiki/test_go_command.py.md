# test_go_command.py

> 90 nodes

## Key Concepts

- **test_go_command.py** (40 connections) — `server/tests/unit/commands/test_go_command.py`
- **go_command.py** (32 connections) — `server/commands/go_command.py`
- **handle_go_command()** (25 connections) — `server/commands/go_command.py`
- **asyncio** (19 connections)
- **_setup_go_command()** (12 connections) — `server/commands/go_command.py`
- **Any** (12 connections)
- **_execute_movement()** (10 connections) — `server/commands/go_command.py`
- **_validate_exit()** (10 connections) — `server/commands/go_command.py`
- **_validate_player_posture()** (10 connections) — `server/commands/go_command.py`
- **_cancel_rest_if_moving()** (7 connections) — `server/commands/go_command.py`
- **_movement_service_for_go_command()** (6 connections) — `server/commands/go_command.py`
- **test_handle_go_command_refuses_a_quest_gated_exit_until_the_activity_is_done()** (6 connections) — `server/tests/unit/commands/test_go_command.py`
- **_connection_manager_from_go_app()** (5 connections) — `server/commands/go_command.py`
- **_movement_combat_and_event_bus_from_go_app()** (5 connections) — `server/commands/go_command.py`
- **_resolve_async_persistence_from_go_app()** (5 connections) — `server/commands/go_command.py`
- **_gated_go_request()** (5 connections) — `server/tests/unit/commands/test_go_command.py`
- **test_handle_go_command_shows_the_refusal_for_a_gated_exit()** (5 connections) — `server/tests/unit/commands/test_go_command.py`
- **_canonical_room_id_for_go()** (4 connections) — `server/commands/go_command.py`
- **_resolved_direction_for_go_command()** (4 connections) — `server/commands/go_command.py`
- **test_execute_movement_error_handling()** (4 connections) — `server/tests/unit/commands/test_go_command.py`
- **test_execute_movement_failure()** (4 connections) — `server/tests/unit/commands/test_go_command.py`
- **test_execute_movement_fallback_service()** (4 connections) — `server/tests/unit/commands/test_go_command.py`
- **test_execute_movement_success()** (4 connections) — `server/tests/unit/commands/test_go_command.py`
- **test_handle_go_command_invalid_posture()** (4 connections) — `server/tests/unit/commands/test_go_command.py`
- **test_handle_go_command_lets_a_player_holding_the_item_through_a_gated_exit()** (4 connections) — `server/tests/unit/commands/test_go_command.py`
- *... and 65 more nodes in this community*

## Relationships

- [test_rest_command.py](test_rest_command.py.md) (5 shared connections)
- [test_talk_command.py](test_talk_command.py.md) (3 shared connections)
- [test_alias_commands.py](test_alias_commands.py.md) (3 shared connections)
- [test_exit_requirements.py](test_exit_requirements.py.md) (2 shared connections)
- [MovementService](MovementService.md) (2 shared connections)
- [set_quest_activity_reader](set_quest_activity_reader.md) (2 shared connections)
- [DatabaseError](DatabaseError.md) (2 shared connections)
- [movement_helpers.py](movement_helpers.py.md) (2 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)
- [look_command.py](look_command.py.md) (1 shared connections)
- [ConnectionManager](ConnectionManager.md) (1 shared connections)
- [logout_commands.py](logout_commands.py.md) (1 shared connections)

## Source Files

- `server/commands/go_command.py`
- `server/tests/unit/commands/test_go_command.py`

## Audit Trail

- EXTRACTED: 194 (97%)
- INFERRED: 5 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*