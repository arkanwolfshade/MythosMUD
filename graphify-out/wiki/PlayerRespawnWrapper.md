# PlayerRespawnWrapper

> 35 nodes

## Key Concepts

- **test_player_respawn_wrapper.py** (19 connections) — `server/tests/unit/game/test_player_respawn_wrapper.py`
- **_wrapper_for()** (13 connections) — `server/tests/unit/game/test_player_respawn_wrapper.py`
- **PlayerRespawnWrapper** (12 connections) — `server/game/player_respawn_wrapper.py`
- **asyncio** (10 connections)
- **_dead_player()** (8 connections) — `server/tests/unit/game/test_player_respawn_wrapper.py`
- **_respawn_service()** (8 connections) — `server/tests/unit/game/test_player_respawn_wrapper.py`
- **.respawn_player_by_user_id()** (7 connections) — `server/game/player_respawn_wrapper.py`
- **._load_active_players()** (6 connections) — `server/game/player_respawn_wrapper.py`
- **._load_player_for_delirium_respawn()** (6 connections) — `server/game/player_respawn_wrapper.py`
- **.respawn_player_from_delirium_by_user_id()** (6 connections) — `server/game/player_respawn_wrapper.py`
- **test_respawn_from_delirium_not_delirious()** (6 connections) — `server/tests/unit/game/test_player_respawn_wrapper.py`
- **test_respawn_from_delirium_picks_the_delirious_character_among_several()** (6 connections) — `server/tests/unit/game/test_player_respawn_wrapper.py`
- **_resolve_respawn_room_data()** (5 connections) — `server/game/player_respawn_wrapper.py`
- **test_respawn_from_delirium_player_not_found()** (5 connections) — `server/tests/unit/game/test_player_respawn_wrapper.py`
- **test_respawn_from_delirium_prefers_the_most_recently_active_delirious_character()** (5 connections) — `server/tests/unit/game/test_player_respawn_wrapper.py`
- **test_respawn_from_delirium_success()** (5 connections) — `server/tests/unit/game/test_player_respawn_wrapper.py`
- **test_respawn_player_by_user_id_reports_what_the_registry_holds()** (5 connections) — `server/tests/unit/game/test_player_respawn_wrapper.py`
- **test_respawn_player_by_user_id_multiple_dead_picks_most_recent()** (4 connections) — `server/tests/unit/game/test_player_respawn_wrapper.py`
- **test_respawn_player_by_user_id_no_players()** (4 connections) — `server/tests/unit/game/test_player_respawn_wrapper.py`
- **test_respawn_player_by_user_id_not_dead()** (4 connections) — `server/tests/unit/game/test_player_respawn_wrapper.py`
- **test_respawn_player_by_user_id_success()** (4 connections) — `server/tests/unit/game/test_player_respawn_wrapper.py`
- **Any** (4 connections)
- **.__init__()** (3 connections) — `server/game/player_respawn_wrapper.py`
- **Respawn a dead player by user ID. This method handles the complete respawn…** (1 connections) — `server/game/player_respawn_wrapper.py`
- **Pick the user's delirious character (lucidity <= -10); an account can have…** (1 connections) — `server/game/player_respawn_wrapper.py`
- *... and 10 more nodes in this community*

## Relationships

- [player_snapshot.py](player_snapshot.py.md) (5 shared connections)
- [ValidationError](ValidationError.md) (5 shared connections)
- [UtilityCommandFactory](UtilityCommandFactory.md) (4 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (2 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (2 shared connections)
- [player_service.py](player_service.py.md) (1 shared connections)
- [PlayerRespawnService](PlayerRespawnService.md) (1 shared connections)
- [DatabaseError](DatabaseError.md) (1 shared connections)

## Source Files

- `server/game/player_respawn_wrapper.py`
- `server/tests/unit/game/test_player_respawn_wrapper.py`

## Audit Trail

- EXTRACTED: 88 (94%)
- INFERRED: 6 (6%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*