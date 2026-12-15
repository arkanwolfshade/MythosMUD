# .container

> 82 nodes

## Key Concepts

- **.container()** (38 connections) — `server/commands/shutdown_sequence.py`
- **quest_commands.py** (31 connections) — `server/commands/quest_commands.py`
- **test_quest_commands.py** (22 connections) — `server/tests/unit/commands/test_quest_commands.py`
- **handle_quest_command()** (20 connections) — `server/commands/quest_commands.py`
- **Any** (18 connections)
- **handle_journal_command()** (13 connections) — `server/commands/quest_commands.py`
- **asyncio** (13 connections)
- **_handle_quest_npc_sub()** (9 connections) — `server/commands/quest_commands.py`
- **npc_definition_id()** (9 connections) — `server/commands/quest_commands.py`
- **_resolve_quest_command_context()** (9 connections) — `server/commands/quest_commands.py`
- **_get_quest_service()** (8 connections) — `server/commands/quest_commands.py`
- **_get_container_and_persistence()** (7 connections) — `server/commands/quest_commands.py`
- **resolve_npc_in_player_room()** (7 connections) — `server/commands/quest_commands.py`
- **_enter_quest_command_patches()** (7 connections) — `server/tests/unit/commands/test_quest_commands.py`
- **_format_goal_line()** (6 connections) — `server/commands/quest_commands.py`
- **_quest_command_ready()** (6 connections) — `server/commands/quest_commands.py`
- **_resolve_player_id()** (6 connections) — `server/commands/quest_commands.py`
- **test_quest_ask_npc_not_in_room()** (6 connections) — `server/tests/unit/commands/test_quest_commands.py`
- **test_quest_ask_success()** (6 connections) — `server/tests/unit/commands/test_quest_commands.py`
- **test_quest_turnin_npc_not_in_room()** (6 connections) — `server/tests/unit/commands/test_quest_commands.py`
- **test_quest_turnin_success()** (6 connections) — `server/tests/unit/commands/test_quest_commands.py`
- **UUID** (6 connections)
- **_format_one_quest_entry()** (5 connections) — `server/commands/quest_commands.py`
- **_format_quest_log()** (5 connections) — `server/commands/quest_commands.py`
- **_handle_quest_abandon()** (5 connections) — `server/commands/quest_commands.py`
- *... and 57 more nodes in this community*

## Relationships

- [test_talk_command.py](test_talk_command.py.md) (5 shared connections)
- [QuestService](QuestService.md) (3 shared connections)
- [test_alias_commands.py](test_alias_commands.py.md) (3 shared connections)
- [test_lifespan_event_subscriptions.py](test_lifespan_event_subscriptions.py.md) (3 shared connections)
- [test_follow_commands_registry.py](test_follow_commands_registry.py.md) (2 shared connections)
- [test_shutdown_sequence.py](test_shutdown_sequence.py.md) (2 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (2 shared connections)
- [test_admin_setlucidity_command.py](test_admin_setlucidity_command.py.md) (2 shared connections)
- [CombatCommandHandler](CombatCommandHandler.md) (2 shared connections)
- [test_communication_commands_flows.py](test_communication_commands_flows.py.md) (2 shared connections)
- [position_commands.py](position_commands.py.md) (2 shared connections)
- [test_inventory_use_command.py](test_inventory_use_command.py.md) (2 shared connections)

## Source Files

- `server/commands/quest_commands.py`
- `server/commands/shutdown_sequence.py`
- `server/tests/unit/commands/test_quest_commands.py`

## Audit Trail

- EXTRACTED: 180 (82%)
- INFERRED: 40 (18%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*