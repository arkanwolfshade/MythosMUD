# _get_npc_occupants_in_room

> 30 nodes

## Key Concepts

- **_get_npc_occupants_in_room()** (16 connections) — `server/commands/look_npc.py`
- **test_look_npc_occupants.py** (13 connections) — `server/tests/unit/commands/test_look_npc_occupants.py`
- **_should_include_npc()** (12 connections) — `server/commands/look_npc.py`
- **test_an_unrecognised_type_is_listed_as_a_passive_mob()** (7 connections) — `server/tests/unit/commands/test_look_npc_occupants.py`
- **test_lists_each_live_npc_in_the_room_with_its_disposition()** (6 connections) — `server/tests/unit/commands/test_look_npc_occupants.py`
- **_get_npcs_in_room()** (5 connections) — `server/commands/look_npc.py`
- **_lifecycle()** (5 connections) — `server/tests/unit/commands/test_look_npc_occupants.py`
- **_npc()** (5 connections) — `server/tests/unit/commands/test_look_npc_occupants.py`
- **test_skips_the_dead_and_the_unnamed()** (5 connections) — `server/tests/unit/commands/test_look_npc_occupants.py`
- **test_the_names_helper_is_the_same_list_without_dispositions()** (5 connections) — `server/tests/unit/commands/test_look_npc_occupants.py`
- **asyncio** (5 connections)
- **test_should_include_npc()** (3 connections) — `server/tests/unit/commands/test_look_npc_helpers.py`
- **test_should_include_npc_no_name()** (3 connections) — `server/tests/unit/commands/test_look_npc_helpers.py`
- **test_should_include_npc_not_alive()** (3 connections) — `server/tests/unit/commands/test_look_npc_helpers.py`
- **test_no_lifecycle_manager_means_no_npcs()** (3 connections) — `server/tests/unit/commands/test_look_npc_occupants.py`
- **test_should_include_npc_alive_with_name()** (3 connections) — `server/tests/unit/commands/test_look_npc.py`
- **test_should_include_npc_dead()** (3 connections) — `server/tests/unit/commands/test_look_npc.py`
- **test_should_include_npc_no_name()** (3 connections) — `server/tests/unit/commands/test_look_npc.py`
- **NpcOccupant** (1 connections)
- **Check if an NPC should be included in the results (has name and is alive).** (1 connections) — `server/commands/look_npc.py`
- **Get list of NPC names in a room from lifecycle manager.** (1 connections) — `server/commands/look_npc.py`
- **The NPCs in a room as ``{name, disposition}``, from the lifecycle manager…** (1 connections) — `server/commands/look_npc.py`
- **Test _should_include_npc() returns True for valid NPC.** (1 connections) — `server/tests/unit/commands/test_look_npc_helpers.py`
- **Test _should_include_npc() returns False when no name.** (1 connections) — `server/tests/unit/commands/test_look_npc_helpers.py`
- **Test _should_include_npc() returns False when not alive.** (1 connections) — `server/tests/unit/commands/test_look_npc_helpers.py`
- *... and 5 more nodes in this community*

## Relationships

- [test_look_npc.py](test_look_npc.py.md) (13 shared connections)
- [NpcDisposition](NpcDisposition.md) (6 shared connections)
- [get_hallucinated_exits](get_hallucinated_exits.md) (2 shared connections)
- [_get_lifecycle_manager](_get_lifecycle_manager.md) (1 shared connections)
- [_get_npc_room_id](_get_npc_room_id.md) (1 shared connections)

## Source Files

- `server/commands/look_npc.py`
- `server/tests/unit/commands/test_look_npc.py`
- `server/tests/unit/commands/test_look_npc_helpers.py`
- `server/tests/unit/commands/test_look_npc_occupants.py`

## Audit Trail

- EXTRACTED: 66 (94%)
- INFERRED: 4 (6%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*