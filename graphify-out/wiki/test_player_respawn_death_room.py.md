# test_player_respawn_death_room.py

> 11 nodes

## Key Concepts

- **test_player_respawn_death_room.py** (14 connections) — `server/tests/unit/services/test_player_respawn_death_room.py`
- **record_death_room()** (9 connections) — `server/services/player_respawn_state.py`
- **_player()** (8 connections) — `server/tests/unit/services/test_player_respawn_death_room.py`
- **test_ignores_non_rooms()** (4 connections) — `server/tests/unit/services/test_player_respawn_death_room.py`
- **test_records_room_id_but_never_writes_it_as_the_display_name()** (4 connections) — `server/tests/unit/services/test_player_respawn_death_room.py`
- **test_clear_removes_both_keys()** (3 connections) — `server/tests/unit/services/test_player_respawn_death_room.py`
- **test_keeps_an_existing_display_name()** (3 connections) — `server/tests/unit/services/test_player_respawn_death_room.py`
- **parametrize** (1 connections)
- **Keep the pre-limbo death room on the player's stats, for the death interstitial…** (1 connections) — `server/services/player_respawn_state.py`
- **Unit tests for the death-room bookkeeping on the player aggregate (#910,…** (1 connections) — `server/tests/unit/services/test_player_respawn_death_room.py`
- **The raw room ID must not land in death_location; login re-resolves the name…** (1 connections) — `server/tests/unit/services/test_player_respawn_death_room.py`

## Relationships

- [player_snapshot.py](player_snapshot.py.md) (6 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (6 shared connections)
- [FakeDatabase](FakeDatabase.md) (2 shared connections)
- [PlayerRespawnService](PlayerRespawnService.md) (1 shared connections)

## Source Files

- `server/services/player_respawn_state.py`
- `server/tests/unit/services/test_player_respawn_death_room.py`

## Audit Trail

- EXTRACTED: 32 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*