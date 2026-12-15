# movement_helpers.py

> 41 nodes

## Key Concepts

- **movement_helpers.py** (30 connections) — `server/game/movement_helpers.py`
- **check_combat_state()** (10 connections) — `server/game/movement_helpers.py`
- **validate_exit()** (10 connections) — `server/game/movement_helpers.py`
- **validate_player_room_membership()** (10 connections) — `server/game/movement_helpers.py`
- **._validate_movement()** (9 connections) — `server/game/movement_service.py`
- **check_player_posture()** (8 connections) — `server/game/movement_helpers.py`
- **extract_player_id()** (6 connections) — `server/game/movement_helpers.py`
- **._validate_movement_rooms()** (6 connections) — `server/game/movement_service.py`
- **_exit_requirement()** (5 connections) — `server/game/movement_helpers.py`
- **Any** (5 connections)
- **UUID** (5 connections)
- **ExitRequirement** (4 connections) — `server/game/movement_helpers.py`
- **_quest_activity_done()** (4 connections) — `server/game/movement_helpers.py`
- **._exit_open_to_player()** (4 connections) — `server/game/movement_service.py`
- **test_check_combat_state_allows_without_service()** (3 connections) — `server/tests/unit/game/test_movement_service.py`
- **test_check_combat_state_blocks_when_in_combat()** (3 connections) — `server/tests/unit/game/test_movement_service.py`
- **test_check_player_posture_blocks_sitting()** (3 connections) — `server/tests/unit/game/test_movement_service.py`
- **test_validate_exit_found()** (3 connections) — `server/tests/unit/game/test_movement_service.py`
- **test_validate_exit_no_exits()** (3 connections) — `server/tests/unit/game/test_movement_service.py`
- **test_validate_exit_target_missing_in_persistence()** (3 connections) — `server/tests/unit/game/test_movement_service.py`
- **_text()** (2 connections) — `server/game/movement_helpers.py`
- **NamedTuple** (1 connections)
- **PlayerCombatService** (1 connections)
- **Movement validation helpers for MovementService. Cohesive validation and room-…** (1 connections) — `server/game/movement_helpers.py`
- **Check if player posture allows movement (only standing allowed).** (1 connections) — `server/game/movement_helpers.py`
- *... and 16 more nodes in this community*

## Relationships

- [test_movement_service.py](test_movement_service.py.md) (13 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (8 shared connections)
- [test_exit_requirements.py](test_exit_requirements.py.md) (6 shared connections)
- [MovementService](MovementService.md) (6 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (3 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (2 shared connections)
- [DatabaseError](DatabaseError.md) (2 shared connections)
- [test_go_command.py](test_go_command.py.md) (2 shared connections)
- [event_types.py](event_types.py.md) (1 shared connections)
- [quest_service.py](quest_service.py.md) (1 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (1 shared connections)

## Source Files

- `server/game/movement_helpers.py`
- `server/game/movement_service.py`
- `server/tests/unit/game/test_movement_service.py`

## Audit Trail

- EXTRACTED: 102 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*