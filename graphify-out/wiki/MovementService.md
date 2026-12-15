# MovementService

> 184 nodes

## Key Concepts

- **MovementService** (64 connections) — `server/game/movement_service.py`
- **PlayerPositionService** (54 connections) — `server/services/player_position_service.py`
- **test_movement_unit_of_work.py** (45 connections) — `server/tests/unit/game/test_movement_unit_of_work.py`
- **test_player_position_service.py** (39 connections) — `server/tests/unit/services/test_player_position_service.py`
- **player_position_service.py** (21 connections) — `server/services/player_position_service.py`
- **asyncio** (19 connections)
- **test_registry_movement.py** (18 connections) — `server/tests/integration/test_registry_movement.py`
- **_exit_setup()** (15 connections) — `server/tests/unit/game/test_movement_unit_of_work.py`
- **UUID** (14 connections)
- **._move_in_unit()** (13 connections) — `server/game/movement_service.py`
- **test_a_move_racing_a_posture_change_loses_neither()** (13 connections) — `server/tests/integration/test_registry_movement.py`
- **_registry()** (13 connections) — `server/tests/unit/services/test_player_position_service.py`
- **PositionPlayer** (12 connections) — `server/services/player_position_service.py`
- **.change_position()** (12 connections) — `server/services/player_position_service.py`
- **._execute_move_locked()** (11 connections) — `server/game/movement_service.py`
- **asyncio** (11 connections)
- **test_walking_out_of_the_tutorial_flushes_its_instance_only_after_the_commit()** (10 connections) — `server/tests/unit/game/test_movement_unit_of_work.py`
- **PositionChangeResponse** (8 connections) — `server/services/player_position_service.py`
- **.move_player()** (7 connections) — `server/game/movement_service.py`
- **test_a_failed_commit_leaves_the_players_room_where_it_was()** (7 connections) — `server/tests/unit/game/test_movement_unit_of_work.py`
- **test_a_player_the_registry_does_not_know_cannot_move()** (7 connections) — `server/tests/unit/game/test_movement_unit_of_work.py`
- **_wire_simple_move()** (7 connections) — `server/tests/unit/game/test_movement_unit_of_work.py`
- **._maybe_trigger_room_entry_hallucination()** (6 connections) — `server/game/movement_service.py`
- **_create_player()** (6 connections) — `server/tests/integration/test_registry_movement.py`
- **_committed_changes()** (6 connections) — `server/tests/unit/game/test_movement_unit_of_work.py`
- *... and 159 more nodes in this community*

## Relationships

- [PlayerRegistry](PlayerRegistry.md) (21 shared connections)
- [FakeDatabase](FakeDatabase.md) (20 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (14 shared connections)
- [test_movement_service.py](test_movement_service.py.md) (12 shared connections)
- [FollowService](FollowService.md) (12 shared connections)
- [position_commands.py](position_commands.py.md) (12 shared connections)
- [DatabaseError](DatabaseError.md) (9 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (6 shared connections)
- [movement_helpers.py](movement_helpers.py.md) (6 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (5 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (4 shared connections)
- [test_rest_command.py](test_rest_command.py.md) (4 shared connections)

## Source Files

- `server/game/movement_service.py`
- `server/services/player_position_service.py`
- `server/tests/integration/test_registry_movement.py`
- `server/tests/unit/game/test_movement_service.py`
- `server/tests/unit/game/test_movement_unit_of_work.py`
- `server/tests/unit/services/test_player_position_service.py`

## Audit Trail

- EXTRACTED: 437 (88%)
- INFERRED: 61 (12%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*