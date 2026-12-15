# test_look_room.py

> 55 nodes

## Key Concepts

- **test_look_room.py** (45 connections) — `server/tests/unit/commands/test_look_room.py`
- **asyncio** (18 connections)
- **_filter_other_players()** (17 connections) — `server/commands/look_room.py`
- **_format_containers_section()** (11 connections) — `server/commands/look_room.py`
- **_format_npcs_section()** (10 connections) — `server/commands/look_room.py`
- **_get_room_id()** (10 connections) — `server/commands/look_room.py`
- **Any** (10 connections)
- **_handle_direction_look()** (7 connections) — `server/commands/look_room.py`
- **_try_lookup_phantom_implicit()** (7 connections) — `server/commands/look_room.py`
- **test_format_npcs_section_includes_viewer_phantom()** (5 connections) — `server/tests/unit/commands/test_look_room.py`
- **test_format_npcs_section_with_npcs()** (5 connections) — `server/tests/unit/commands/test_look_room.py`
- **test_handle_direction_look_success()** (5 connections) — `server/tests/unit/commands/test_look_room.py`
- **test_handle_room_look_hallucinates_exits_for_deranged_viewer()** (5 connections) — `server/tests/unit/commands/test_look_room.py`
- **test_handle_room_look_success()** (5 connections) — `server/tests/unit/commands/test_look_room.py`
- **test_filter_other_players_excludes_current()** (4 connections) — `server/tests/unit/commands/test_look_room.py`
- **test_filter_other_players_no_name_attribute()** (4 connections) — `server/tests/unit/commands/test_look_room.py`
- **test_format_containers_section_empty()** (4 connections) — `server/tests/unit/commands/test_look_room.py`
- **test_format_containers_section_names_come_from_persistence_metadata_json()** (4 connections) — `server/tests/unit/commands/test_look_room.py`
- **test_format_containers_section_no_persistence()** (4 connections) — `server/tests/unit/commands/test_look_room.py`
- **test_format_containers_section_no_room_id()** (4 connections) — `server/tests/unit/commands/test_look_room.py`
- **test_format_containers_section_with_containers()** (4 connections) — `server/tests/unit/commands/test_look_room.py`
- **test_format_npcs_section_empty()** (4 connections) — `server/tests/unit/commands/test_look_room.py`
- **test_format_npcs_section_no_room_id()** (4 connections) — `server/tests/unit/commands/test_look_room.py`
- **test_handle_direction_look_no_exit()** (4 connections) — `server/tests/unit/commands/test_look_room.py`
- **test_handle_direction_look_target_room_not_found()** (4 connections) — `server/tests/unit/commands/test_look_room.py`
- *... and 30 more nodes in this community*

## Relationships

- [test_look_room_helpers.py](test_look_room_helpers.py.md) (22 shared connections)
- [get_hallucinated_exits](get_hallucinated_exits.md) (17 shared connections)
- [test_look_player.py](test_look_player.py.md) (5 shared connections)
- [NpcDisposition](NpcDisposition.md) (4 shared connections)
- [MessageCategory](MessageCategory.md) (4 shared connections)
- [CorruptionTier](CorruptionTier.md) (1 shared connections)
- [.state](state.md) (1 shared connections)

## Source Files

- `server/commands/look_room.py`
- `server/tests/unit/commands/test_look_room.py`
- `server/tests/unit/realtime/test_visual_indicator.py`

## Audit Trail

- EXTRACTED: 150 (97%)
- INFERRED: 5 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*