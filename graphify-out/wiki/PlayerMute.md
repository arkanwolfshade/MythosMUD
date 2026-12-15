# PlayerMute

> 38 nodes

## Key Concepts

- **PlayerMute** (16 connections) — `server/persistence/repositories/player_mute_repository.py`
- **PlayerMuteRepository** (15 connections) — `server/persistence/repositories/player_mute_repository.py`
- **test_game_bundle_mute_load.py** (14 connections) — `server/tests/unit/container/test_game_bundle_mute_load.py`
- **test_player_mute_repository.py** (14 connections) — `server/tests/unit/persistence/repositories/test_player_mute_repository.py`
- **_Session** (11 connections) — `server/tests/unit/persistence/repositories/test_player_mute_repository.py`
- **_Repo** (8 connections) — `server/tests/unit/container/test_game_bundle_mute_load.py`
- **test_database_errors_raise_database_error()** (7 connections) — `server/tests/unit/persistence/repositories/test_player_mute_repository.py`
- **test_delete_reports_whether_a_row_was_removed()** (7 connections) — `server/tests/unit/persistence/repositories/test_player_mute_repository.py`
- **test_load_active_maps_rows()** (7 connections) — `server/tests/unit/persistence/repositories/test_player_mute_repository.py`
- **test_upsert_binds_stringified_ids_and_commits()** (7 connections) — `server/tests/unit/persistence/repositories/test_player_mute_repository.py`
- **_Result** (6 connections) — `server/tests/unit/persistence/repositories/test_player_mute_repository.py`
- **.upsert()** (6 connections) — `server/persistence/repositories/player_mute_repository.py`
- **test_load_player_mutes_fills_user_manager_index()** (6 connections) — `server/tests/unit/container/test_game_bundle_mute_load.py`
- **_use_session()** (6 connections) — `server/tests/unit/persistence/repositories/test_player_mute_repository.py`
- **test_load_player_mutes_database_error_starts_with_no_mutes()** (5 connections) — `server/tests/unit/container/test_game_bundle_mute_load.py`
- **MonkeyPatch** (5 connections)
- **asyncio** (4 connections)
- **.load_active()** (3 connections) — `server/tests/unit/container/test_game_bundle_mute_load.py`
- **test_load_player_mutes_without_user_manager_is_noop()** (3 connections) — `server/tests/unit/container/test_game_bundle_mute_load.py`
- **.execute()** (3 connections) — `server/tests/unit/persistence/repositories/test_player_mute_repository.py`
- **asyncio** (3 connections)
- **.__init__()** (2 connections) — `server/tests/unit/container/test_game_bundle_mute_load.py`
- **_broken_session_maker()** (2 connections) — `server/tests/unit/persistence/repositories/test_player_mute_repository.py`
- **.__init__()** (2 connections) — `server/tests/unit/persistence/repositories/test_player_mute_repository.py`
- **.all()** (1 connections) — `server/tests/unit/persistence/repositories/test_player_mute_repository.py`
- *... and 13 more nodes in this community*

## Relationships

- [log_and_raise](log_and_raise.md) (11 shared connections)
- [DatabaseError](DatabaseError.md) (8 shared connections)
- [test_player_aliases_and_mutes_db.py](test_player_aliases_and_mutes_db.py.md) (4 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (4 shared connections)
- [UserManager](UserManager.md) (3 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [NpcDisposition](NpcDisposition.md) (1 shared connections)

## Source Files

- `server/persistence/repositories/player_mute_repository.py`
- `server/tests/unit/container/test_game_bundle_mute_load.py`
- `server/tests/unit/persistence/repositories/test_player_mute_repository.py`

## Audit Trail

- EXTRACTED: 88 (85%)
- INFERRED: 16 (15%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*