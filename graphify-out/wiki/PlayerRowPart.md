# PlayerRowPart

> 80 nodes

## Key Concepts

- **PlayerRowPart** (51 connections) — `server/game/player_registry/player_row.py`
- **fakes.py** (22 connections) — `server/tests/unit/game/player_registry/fakes.py`
- **test_player_row.py** (21 connections) — `server/tests/unit/game/player_registry/test_player_row.py`
- **row_data()** (17 connections) — `server/tests/unit/game/player_registry/fakes.py`
- **_written()** (9 connections) — `server/tests/unit/game/player_registry/test_player_row.py`
- **._set_column()** (7 connections) — `server/game/player_registry/player_row.py`
- **test_captured_write_sends_only_what_changed()** (7 connections) — `server/tests/unit/game/player_registry/test_player_row.py`
- **datetime** (6 connections)
- **test_fetch_player_row()** (5 connections) — `server/tests/unit/game/player_registry/test_player_row.py`
- **.touch_last_active()** (4 connections) — `server/game/player_registry/player_row.py`
- **test_a_failed_lazy_flush_sends_its_changes_again()** (4 connections) — `server/tests/unit/game/player_registry/test_player_row.py`
- **test_remove_stat_sends_the_key_as_null_which_removes_it()** (4 connections) — `server/tests/unit/game/player_registry/test_player_row.py`
- **test_rollback_restores_state_and_flags()** (4 connections) — `server/tests/unit/game/player_registry/test_player_row.py`
- **UUID** (4 connections)
- **.created_at()** (3 connections) — `server/game/player_registry/player_row.py`
- **.deleted_at()** (3 connections) — `server/game/player_registry/player_row.py`
- **.last_active()** (3 connections) — `server/game/player_registry/player_row.py`
- **.set_admin()** (3 connections) — `server/game/player_registry/player_row.py`
- **.set_current_room_id()** (3 connections) — `server/game/player_registry/player_row.py`
- **.set_experience()** (3 connections) — `server/game/player_registry/player_row.py`
- **.set_respawn_room_id()** (3 connections) — `server/game/player_registry/player_row.py`
- **.set_tutorial_instance_id()** (3 connections) — `server/game/player_registry/player_row.py`
- **_raw_row()** (3 connections) — `server/tests/unit/game/player_registry/test_player_row.py`
- **test_set_stat_can_require_a_sync_commit()** (3 connections) — `server/tests/unit/game/player_registry/test_player_row.py`
- **test_set_stat_marks_lazy_dirty_only_on_change()** (3 connections) — `server/tests/unit/game/player_registry/test_player_row.py`
- *... and 55 more nodes in this community*

## Relationships

- [PlayerAggregate](PlayerAggregate.md) (30 shared connections)
- [FakeDatabase](FakeDatabase.md) (10 shared connections)
- [PlayerQuestsPart](PlayerQuestsPart.md) (4 shared connections)
- [test_logout_last_active.py](test_logout_last_active.py.md) (1 shared connections)
- [PlayerEffectsPart](PlayerEffectsPart.md) (1 shared connections)
- [test_player_inventory.py](test_player_inventory.py.md) (1 shared connections)
- [test_player_presence_tracker.py](test_player_presence_tracker.py.md) (1 shared connections)

## Source Files

- `server/game/player_registry/aggregate.py`
- `server/game/player_registry/player_row.py`
- `server/tests/unit/game/player_registry/fakes.py`
- `server/tests/unit/game/player_registry/test_player_row.py`

## Audit Trail

- EXTRACTED: 154 (95%)
- INFERRED: 8 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*