# test_room_write_procedures.py

> 65 nodes

## Key Concepts

- **session_factory()** (70 connections) — `server/tests/fixtures/integration/__init__.py`
- **test_room_write_procedures.py** (14 connections) — `server/tests/integration/test_room_write_procedures.py`
- **AsyncSession** (13 connections)
- **async_sessionmaker** (12 connections)
- **asyncio** (11 connections)
- **integration** (11 connections)
- **test_update_room_properties_clears_environment_to_null()** (8 connections) — `server/tests/integration/test_room_write_procedures.py`
- **test_update_room_properties_leaves_environment_alone_when_not_set()** (8 connections) — `server/tests/integration/test_room_write_procedures.py`
- **test_update_room_properties_unknown_room_returns_false()** (8 connections) — `server/tests/integration/test_room_write_procedures.py`
- **test_update_room_properties_writes_and_reads_back()** (8 connections) — `server/tests/integration/test_room_write_procedures.py`
- **_call_update_room_properties()** (7 connections) — `server/tests/integration/test_room_write_procedures.py`
- **test_create_room_link_duplicate_direction_raises_integrity_error()** (7 connections) — `server/tests/integration/test_room_write_procedures.py`
- **test_create_room_link_unknown_room_returns_false()** (7 connections) — `server/tests/integration/test_room_write_procedures.py`
- **test_create_room_link_writes_a_single_row()** (7 connections) — `server/tests/integration/test_room_write_procedures.py`
- **test_delete_room_link_missing_exit_returns_false()** (7 connections) — `server/tests/integration/test_room_write_procedures.py`
- **test_delete_room_link_removes_the_row()** (7 connections) — `server/tests/integration/test_room_write_procedures.py`
- **test_update_room_link_changes_target_and_attributes()** (7 connections) — `server/tests/integration/test_room_write_procedures.py`
- **test_update_room_link_missing_exit_returns_false()** (7 connections) — `server/tests/integration/test_room_write_procedures.py`
- **emote_row()** (6 connections) — `server/tests/integration/test_emotes_procedures.py`
- **zone_and_subzone()** (6 connections) — `server/tests/integration/test_npcs_zone_config_procedures.py`
- **room_pair()** (6 connections) — `server/tests/integration/test_room_write_procedures.py`
- **holiday_row()** (5 connections) — `server/tests/integration/test_calendar_procedures.py`
- **npc_schedule_row()** (5 connections) — `server/tests/integration/test_calendar_procedures.py`
- **test_get_calendar_holidays_includes_the_new_row()** (5 connections) — `server/tests/integration/test_calendar_procedures.py`
- **test_get_calendar_npc_schedules_includes_the_new_row()** (5 connections) — `server/tests/integration/test_calendar_procedures.py`
- *... and 40 more nodes in this community*

## Relationships

- [test_exploration_procedures.py](test_exploration_procedures.py.md) (11 shared connections)
- [test_players_procedures.py](test_players_procedures.py.md) (9 shared connections)
- [fixtures/integration/__init__.py](fixtures-integration-__init__.py.md) (8 shared connections)
- [test_room_environment_cascade.py](test_room_environment_cascade.py.md) (5 shared connections)
- [test_update_container_found_returns_the_id](test_update_container_found_returns_the_id.md) (4 shared connections)
- [subzone_with_override](subzone_with_override.md) (4 shared connections)
- [User](User.md) (2 shared connections)
- [test_player_aliases_and_mutes_db.py](test_player_aliases_and_mutes_db.py.md) (1 shared connections)
- [room_furniture_loader.py](room_furniture_loader.py.md) (1 shared connections)
- [test_wearable_container_persistence.py](test_wearable_container_persistence.py.md) (1 shared connections)
- [server/models/__init__.py](server-models-__init__.py.md) (1 shared connections)

## Source Files

- `server/tests/fixtures/integration/__init__.py`
- `server/tests/integration/test_calendar_procedures.py`
- `server/tests/integration/test_emotes_procedures.py`
- `server/tests/integration/test_npcs_zone_config_procedures.py`
- `server/tests/integration/test_room_write_procedures.py`

## Audit Trail

- EXTRACTED: 132 (68%)
- INFERRED: 62 (32%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*