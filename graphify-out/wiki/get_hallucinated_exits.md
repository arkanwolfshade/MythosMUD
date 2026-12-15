# get_hallucinated_exits

> 55 nodes

## Key Concepts

- **look_room.py** (44 connections) — `server/commands/look_room.py`
- **_handle_room_look()** (23 connections) — `server/commands/look_room.py`
- **test_look_room_segments.py** (17 connections) — `server/tests/unit/commands/test_look_room_segments.py`
- **get_hallucinated_exits()** (14 connections) — `server/services/exit_hallucination.py`
- **test_exit_hallucination.py** (12 connections) — `server/tests/unit/services/test_exit_hallucination.py`
- **_npc_section_parts()** (11 connections) — `server/commands/look_room.py`
- **exit_hallucination.py** (10 connections) — `server/services/exit_hallucination.py`
- **seed_from()** (7 connections) — `server/services/exit_hallucination.py`
- **test_a_phantom_is_tagged_exactly_like_a_real_hostile()** (6 connections) — `server/tests/unit/commands/test_look_room_segments.py`
- **test_room_look_carries_segments_that_join_to_the_whole_result()** (6 connections) — `server/tests/unit/commands/test_look_room_segments.py`
- **_npc_section_lines()** (5 connections) — `server/commands/look_room.py`
- **mulberry32()** (5 connections) — `server/services/exit_hallucination.py`
- **test_room_look_with_nobody_here_has_no_segments()** (5 connections) — `server/tests/unit/commands/test_look_room_segments.py`
- **asyncio** (5 connections)
- **_classify_containers_and_corpses()** (4 connections) — `server/commands/look_room.py`
- **_container_metadata()** (3 connections) — `server/commands/look_room.py`
- **_joined_with_newlines()** (3 connections) — `server/commands/look_room.py`
- **_hash_string()** (3 connections) — `server/services/exit_hallucination.py`
- **_shuffle()** (3 connections) — `server/services/exit_hallucination.py`
- **_persistence()** (3 connections) — `server/tests/unit/commands/test_look_room_segments.py`
- **_phantom_patches()** (3 connections) — `server/tests/unit/commands/test_look_room_segments.py`
- **_room()** (3 connections) — `server/tests/unit/commands/test_look_room_segments.py`
- **test_section_parts_are_empty_without_npcs_or_a_room()** (3 connections) — `server/tests/unit/commands/test_look_room_segments.py`
- **test_section_parts_style_each_name_by_disposition()** (3 connections) — `server/tests/unit/commands/test_look_room_segments.py`
- **test_get_hallucinated_exits_differs_by_player()** (3 connections) — `server/tests/unit/services/test_exit_hallucination.py`
- *... and 30 more nodes in this community*

## Relationships

- [test_look_room.py](test_look_room.py.md) (17 shared connections)
- [NpcDisposition](NpcDisposition.md) (13 shared connections)
- [test_look_room_helpers.py](test_look_room_helpers.py.md) (9 shared connections)
- [AttributeError](AttributeError.md) (6 shared connections)
- [test_look_player.py](test_look_player.py.md) (5 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (4 shared connections)
- [test_room_renderer.py](test_room_renderer.py.md) (3 shared connections)
- [_get_npc_occupants_in_room](_get_npc_occupants_in_room.md) (2 shared connections)
- [CorruptionTier](CorruptionTier.md) (2 shared connections)
- [MessageCategory](MessageCategory.md) (1 shared connections)
- [look_command.py](look_command.py.md) (1 shared connections)
- [.state](state.md) (1 shared connections)

## Source Files

- `server/commands/look_room.py`
- `server/services/exit_hallucination.py`
- `server/tests/unit/commands/test_look_room_segments.py`
- `server/tests/unit/services/test_exit_hallucination.py`

## Audit Trail

- EXTRACTED: 154 (99%)
- INFERRED: 2 (1%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*