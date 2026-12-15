# test_exit_requirements.py

> 34 nodes

## Key Concepts

- **test_exit_requirements.py** (34 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **exit_refusal()** (24 connections) — `server/game/movement_helpers.py`
- **_player()** (20 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **_room()** (19 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **asyncio** (19 connections)
- **room_exit_refusal()** (12 connections) — `server/game/movement_helpers.py`
- **_wire()** (10 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_a_gate_survives_instance_cloning_with_its_exit_target_remapped()** (7 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_an_exit_needing_an_item_and_an_activity_needs_both()** (7 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **_stack()** (6 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_a_gated_exit_opens_for_a_player_holding_the_item()** (6 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_a_quest_gate_with_an_unreadable_player_id_stays_open()** (6 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_a_quest_gated_exit_opens_once_the_activity_is_done()** (6 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_a_quest_gated_exit_refuses_until_the_activity_is_done()** (6 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_room_exit_refusal_allows_the_move_when_any_way_to_the_room_is_open()** (6 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_room_exit_refusal_applies_a_quest_gate_to_flee_and_follow()** (6 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_the_item_counts_inside_a_carried_container()** (6 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_the_item_counts_when_equipped()** (6 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_the_quest_is_not_asked_when_the_item_already_refuses()** (6 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_a_gated_exit_refuses_a_player_without_the_item()** (5 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_a_missing_refusal_text_falls_back_to_the_default()** (5 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_a_quest_gate_with_no_reader_wired_stays_open_rather_than_trap_the_player()** (5 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_a_room_without_requirements_never_refuses()** (5 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_malformed_requirements_fail_open_rather_than_trap_the_player()** (5 connections) — `server/tests/unit/game/test_exit_requirements.py`
- **test_only_the_gated_direction_is_closed()** (5 connections) — `server/tests/unit/game/test_exit_requirements.py`
- *... and 9 more nodes in this community*

## Relationships

- [movement_helpers.py](movement_helpers.py.md) (6 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (5 shared connections)
- [set_quest_activity_reader](set_quest_activity_reader.md) (3 shared connections)
- [test_go_command.py](test_go_command.py.md) (2 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (1 shared connections)
- [event_types.py](event_types.py.md) (1 shared connections)
- [instance_manager.py](instance_manager.py.md) (1 shared connections)

## Source Files

- `server/game/movement_helpers.py`
- `server/tests/unit/game/test_exit_requirements.py`

## Audit Trail

- EXTRACTED: 140 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*