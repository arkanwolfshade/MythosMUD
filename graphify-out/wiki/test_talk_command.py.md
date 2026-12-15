# test_talk_command.py

> 112 nodes

## Key Concepts

- **test_talk_command.py** (52 connections) — `server/tests/unit/commands/test_talk_command.py`
- **talk_command.py** (43 connections) — `server/commands/talk_command.py`
- **DialoguePrompt** (30 connections) — `server/game/dialogue/dialogue_service.py`
- **asyncio** (24 connections)
- **test_dialogue_service.py** (16 connections) — `server/tests/unit/game/test_dialogue_service.py`
- **_emit_prompt()** (15 connections) — `server/commands/talk_command.py`
- **_talk_by_option_index()** (15 connections) — `server/commands/talk_command.py`
- **FakeDialogue** (14 connections) — `server/tests/unit/commands/test_talk_command.py`
- **dialogue_service.py** (14 connections) — `server/game/dialogue/dialogue_service.py`
- **_send_prompt()** (13 connections) — `server/commands/talk_command.py`
- **_talk_with_npc()** (13 connections) — `server/commands/talk_command.py`
- **format_dialogue_prompt()** (13 connections) — `server/game/dialogue/dialogue_service.py`
- **handle_talk_command()** (12 connections) — `server/commands/talk_command.py`
- **get_dialogue_service()** (12 connections) — `server/game/dialogue/dialogue_service.py`
- **ActionRig** (11 connections) — `server/tests/unit/commands/test_talk_command.py`
- **open_dialogue()** (11 connections) — `server/commands/talk_command.py`
- **reply_to_dialogue()** (11 connections) — `server/commands/talk_command.py`
- **format_dialogue_options()** (10 connections) — `server/game/dialogue/dialogue_service.py`
- **game/dialogue/__init__.py** (10 connections) — `server/game/dialogue/__init__.py`
- **DialogueCursor** (9 connections) — `server/game/dialogue/dialogue_service.py`
- **_reply()** (9 connections) — `server/tests/unit/commands/test_talk_command.py`
- **test_talk_by_option_index_speaks_as_the_cursors_npc_in_the_players_room()** (9 connections) — `server/tests/unit/commands/test_talk_command.py`
- **_resolve_player_id()** (8 connections) — `server/commands/talk_command.py`
- **test_talk_by_option_index_runs_the_chosen_node_actions()** (8 connections) — `server/tests/unit/commands/test_talk_command.py`
- **test_talk_does_not_run_actions_when_there_are_none()** (8 connections) — `server/tests/unit/commands/test_talk_command.py`
- *... and 87 more nodes in this community*

## Relationships

- [DialogueService](DialogueService.md) (15 shared connections)
- [test_communication_commands_flows.py](test_communication_commands_flows.py.md) (13 shared connections)
- [test_scripted_actions.py](test_scripted_actions.py.md) (10 shared connections)
- [PlayerSnapshot](PlayerSnapshot.md) (7 shared connections)
- [object](object.md) (6 shared connections)
- [.container](container.md) (5 shared connections)
- [DatabaseError](DatabaseError.md) (5 shared connections)
- [test_lifespan_event_subscriptions.py](test_lifespan_event_subscriptions.py.md) (4 shared connections)
- [test_ground_command_registry.py](test_ground_command_registry.py.md) (3 shared connections)
- [player_service.py](player_service.py.md) (3 shared connections)
- [hallucinations.py](hallucinations.py.md) (3 shared connections)
- [test_chat_npc_system.py](test_chat_npc_system.py.md) (3 shared connections)

## Source Files

- `server/commands/talk_command.py`
- `server/game/dialogue/__init__.py`
- `server/game/dialogue/dialogue_service.py`
- `server/tests/unit/commands/test_talk_command.py`
- `server/tests/unit/game/test_dialogue_service.py`

## Audit Trail

- EXTRACTED: 333 (94%)
- INFERRED: 20 (6%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*