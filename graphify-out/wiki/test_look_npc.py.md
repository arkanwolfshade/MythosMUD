# test_look_npc.py

> 130 nodes

## Key Concepts

- **test_look_npc.py** (59 connections) — `server/tests/unit/commands/test_look_npc.py`
- **test_look_npc_helpers.py** (34 connections) — `server/tests/unit/commands/test_look_npc_helpers.py`
- **look_npc.py** (30 connections) — `server/commands/look_npc.py`
- **_parse_stat_datetime()** (16 connections) — `server/commands/look_npc.py`
- **_format_npc_description()** (15 connections) — `server/commands/look_npc.py`
- **_parse_npc_stats_dict()** (14 connections) — `server/commands/look_npc.py`
- **Any** (14 connections)
- **_format_npc_stats_for_admin()** (12 connections) — `server/commands/look_npc.py`
- **_format_lifecycle_info()** (11 connections) — `server/commands/look_npc.py`
- **_format_core_attributes()** (10 connections) — `server/commands/look_npc.py`
- **_format_other_stats()** (10 connections) — `server/commands/look_npc.py`
- **_try_lookup_npc_implicit()** (10 connections) — `server/commands/look_npc.py`
- **_find_matching_npcs()** (9 connections) — `server/commands/look_npc.py`
- **_format_single_npc_result()** (9 connections) — `server/commands/look_npc.py`
- **asyncio** (7 connections)
- **_format_multiple_npcs_result()** (6 connections) — `server/commands/look_npc.py`
- **test_format_npc_stats_for_admin_no_npc_id()** (4 connections) — `server/tests/unit/commands/test_look_npc.py`
- **test_format_npc_stats_for_admin_success()** (4 connections) — `server/tests/unit/commands/test_look_npc.py`
- **test_format_single_npc_result_success()** (4 connections) — `server/tests/unit/commands/test_look_npc.py`
- **test_format_single_npc_result_with_admin_stats()** (4 connections) — `server/tests/unit/commands/test_look_npc.py`
- **test_try_lookup_npc_implicit_multiple_matches()** (4 connections) — `server/tests/unit/commands/test_look_npc.py`
- **test_try_lookup_npc_implicit_no_npcs()** (4 connections) — `server/tests/unit/commands/test_look_npc.py`
- **test_try_lookup_npc_implicit_success()** (4 connections) — `server/tests/unit/commands/test_look_npc.py`
- **test_format_core_attributes()** (3 connections) — `server/tests/unit/commands/test_look_npc_helpers.py`
- **test_format_core_attributes_empty()** (3 connections) — `server/tests/unit/commands/test_look_npc_helpers.py`
- *... and 105 more nodes in this community*

## Relationships

- [_get_npc_occupants_in_room](_get_npc_occupants_in_room.md) (13 shared connections)
- [_get_npc_room_id](_get_npc_room_id.md) (10 shared connections)
- [_get_lifecycle_manager](_get_lifecycle_manager.md) (6 shared connections)
- [command_error](command_error.md) (3 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (3 shared connections)
- [mock_lifecycle_manager](mock_lifecycle_manager.md) (2 shared connections)
- [OccupantFormatter](OccupantFormatter.md) (1 shared connections)
- [look_command.py](look_command.py.md) (1 shared connections)
- [NpcDisposition](NpcDisposition.md) (1 shared connections)
- [event_types.py](event_types.py.md) (1 shared connections)
- [get_hallucinated_exits](get_hallucinated_exits.md) (1 shared connections)
- [.container](container.md) (1 shared connections)

## Source Files

- `server/commands/look_npc.py`
- `server/tests/unit/commands/test_look_npc.py`
- `server/tests/unit/commands/test_look_npc_helpers.py`

## Audit Trail

- EXTRACTED: 265 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*