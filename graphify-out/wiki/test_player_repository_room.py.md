# test_player_repository_room.py

> 23 nodes

## Key Concepts

- **test_player_repository_room.py** (13 connections) — `server/tests/unit/persistence/test_player_repository_room.py`
- **validate_and_fix_player_room()** (12 connections) — `server/persistence/repositories/player_repository_room.py`
- **should_skip_room_validation()** (10 connections) — `server/persistence/repositories/player_repository_room.py`
- **_player()** (9 connections) — `server/tests/unit/persistence/test_player_repository_room.py`
- **player_repository_room.py** (9 connections) — `server/persistence/repositories/player_repository_room.py`
- **orphaned_room_fallback()** (6 connections) — `server/persistence/repositories/player_repository_room.py`
- **_is_exempt()** (4 connections) — `server/persistence/repositories/player_repository_room.py`
- **test_should_skip_room_validation_tutorial_player_whatever_room_was_saved()** (4 connections) — `server/tests/unit/persistence/test_player_repository_room.py`
- **test_should_not_skip_room_validation_without_a_tutorial_marker()** (3 connections) — `server/tests/unit/persistence/test_player_repository_room.py`
- **test_should_skip_room_validation_empty_cache()** (3 connections) — `server/tests/unit/persistence/test_player_repository_room.py`
- **test_should_skip_room_validation_instanced_room()** (3 connections) — `server/tests/unit/persistence/test_player_repository_room.py`
- **test_validate_and_fix_player_room_already_at_fallback()** (3 connections) — `server/tests/unit/persistence/test_player_repository_room.py`
- **test_validate_and_fix_player_room_fallback_missing_in_cache()** (3 connections) — `server/tests/unit/persistence/test_player_repository_room.py`
- **test_validate_and_fix_player_room_moves_to_foyer()** (3 connections) — `server/tests/unit/persistence/test_player_repository_room.py`
- **test_validate_and_fix_player_room_valid()** (3 connections) — `server/tests/unit/persistence/test_player_repository_room.py`
- **BoundLogger** (1 connections)
- **Player room validation helpers for PlayerRepository. Validates and fixes…** (1 connections) — `server/persistence/repositories/player_repository_room.py`
- **True if a saved room must not be judged: cache empty, an instance room, or a…** (1 connections) — `server/persistence/repositories/player_repository_room.py`
- **Where to move a player whose saved room no longer exists, or None to leave them…** (1 connections) — `server/persistence/repositories/player_repository_room.py`
- **Return True if room validation should be skipped (cache empty, in an instance,…** (1 connections) — `server/persistence/repositories/player_repository_room.py`
- **Validate player's current room and fix it on this copy if invalid. Nothing is…** (1 connections) — `server/persistence/repositories/player_repository_room.py`
- **Unit tests for player_repository_room helpers.** (1 connections) — `server/tests/unit/persistence/test_player_repository_room.py`
- **The reconnect path places tutorial players, so a saved room that no longer…** (1 connections) — `server/tests/unit/persistence/test_player_repository_room.py`

## Relationships

- [PlayerSnapshot](PlayerSnapshot.md) (3 shared connections)
- [log_and_raise](log_and_raise.md) (2 shared connections)
- [FakeDatabase](FakeDatabase.md) (1 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (1 shared connections)

## Source Files

- `server/persistence/repositories/player_repository_room.py`
- `server/tests/unit/persistence/test_player_repository_room.py`

## Audit Trail

- EXTRACTED: 50 (96%)
- INFERRED: 2 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*