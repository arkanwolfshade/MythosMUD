# _FakeMuteRepository

> 31 nodes

## Key Concepts

- **_FakeMuteRepository** (20 connections) — `server/tests/unit/services/test_user_manager.py`
- **test_load_all_mutes_indexes_every_type()** (6 connections) — `server/tests/unit/services/test_user_manager.py`
- **.delete()** (5 connections) — `server/tests/unit/services/test_user_manager.py`
- **_mute()** (5 connections) — `server/tests/unit/services/test_user_manager.py`
- **test_mute_channel_success()** (5 connections) — `server/tests/unit/services/test_user_manager.py`
- **test_mute_global_success()** (5 connections) — `server/tests/unit/services/test_user_manager.py`
- **test_mute_player_database_failure_leaves_memory_untouched()** (5 connections) — `server/tests/unit/services/test_user_manager.py`
- **test_unmute_channel_success()** (5 connections) — `server/tests/unit/services/test_user_manager.py`
- **test_unmute_global_success()** (5 connections) — `server/tests/unit/services/test_user_manager.py`
- **test_unmute_player_not_muted()** (5 connections) — `server/tests/unit/services/test_user_manager.py`
- **test_unmute_player_success()** (5 connections) — `server/tests/unit/services/test_user_manager.py`
- **user_manager()** (5 connections) — `server/tests/unit/services/test_user_manager.py`
- **PlayerMute** (4 connections)
- **.upsert()** (3 connections) — `server/tests/unit/services/test_user_manager.py`
- **mute_repo()** (3 connections) — `server/tests/unit/services/test_user_manager.py`
- **UUID** (3 connections)
- **.__init__()** (2 connections) — `server/tests/unit/services/test_user_manager.py`
- **.load_active()** (2 connections) — `server/tests/unit/services/test_user_manager.py`
- **fixture** (2 connections)
- **MuteType** (2 connections)
- **PlayerMuteRepository** (1 connections)
- **load_all_mutes() fills all three in-memory indexes from the repository.** (1 connections) — `server/tests/unit/services/test_user_manager.py`
- **A failed write must not leave a mute that would silently vanish on restart.** (1 connections) — `server/tests/unit/services/test_user_manager.py`
- **Test unmute_player() successfully unmutes a player.** (1 connections) — `server/tests/unit/services/test_user_manager.py`
- **Test unmute_player() when player is not muted.** (1 connections) — `server/tests/unit/services/test_user_manager.py`
- *... and 6 more nodes in this community*

## Relationships

- [test_user_manager.py](test_user_manager.py.md) (23 shared connections)
- [UserManager](UserManager.md) (9 shared connections)
- [DatabaseError](DatabaseError.md) (3 shared connections)
- [FakeDatabase](FakeDatabase.md) (1 shared connections)

## Source Files

- `server/tests/unit/services/test_user_manager.py`

## Audit Trail

- EXTRACTED: 63 (88%)
- INFERRED: 9 (12%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*