# test_player_deletion_registry.py

> 17 nodes

## Key Concepts

- **test_player_deletion_registry.py** (9 connections) — `server/tests/unit/game/test_player_deletion_registry.py`
- **_Persistence** (7 connections) — `server/tests/unit/game/test_player_deletion_registry.py`
- **test_a_deleted_character_is_written_then_dropped_from_the_registry()** (7 connections) — `server/tests/unit/game/test_player_deletion_registry.py`
- **UUID** (5 connections)
- **_NoAliases** (3 connections) — `server/tests/unit/game/test_player_deletion_registry.py`
- **.get_player_by_id()** (3 connections) — `server/tests/unit/game/test_player_deletion_registry.py`
- **.__init__()** (3 connections) — `server/tests/unit/game/test_player_deletion_registry.py`
- **.delete_player()** (2 connections) — `server/tests/unit/game/test_player_deletion_registry.py`
- **.soft_delete_player()** (2 connections) — `server/tests/unit/game/test_player_deletion_registry.py`
- **SimpleNamespace** (2 connections)
- **.delete_player_aliases_by_id()** (1 connections) — `server/tests/unit/game/test_player_deletion_registry.py`
- **asyncio** (1 connections)
- **MonkeyPatch** (1 connections)
- **parametrize** (1 connections)
- **Deleting a character drops it from the player registry (ADR-029 §3.1, step 8d).…** (1 connections) — `server/tests/unit/game/test_player_deletion_registry.py`
- **What the two delete methods read and call; records how many registry commits…** (1 connections) — `server/tests/unit/game/test_player_deletion_registry.py`
- **A hard delete also removes the character's aliases; that store is not under…** (1 connections) — `server/tests/unit/game/test_player_deletion_registry.py`

## Relationships

- [lucidity_registry](lucidity_registry.md) (2 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (2 shared connections)
- [player_service.py](player_service.py.md) (1 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (1 shared connections)

## Source Files

- `server/tests/unit/game/test_player_deletion_registry.py`

## Audit Trail

- EXTRACTED: 27 (96%)
- INFERRED: 1 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*