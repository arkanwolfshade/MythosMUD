# test_lifespan_event_subscriptions.py

> 35 nodes

## Key Concepts

- **test_lifespan_event_subscriptions.py** (23 connections) — `server/tests/unit/app/test_lifespan_event_subscriptions.py`
- **handler()** (16 connections) — `server/tests/unit/services/test_combat_death_handler.py`
- **subscribe_quest_events()** (15 connections) — `server/app/lifespan_event_subscriptions.py`
- **lifespan_event_subscriptions.py** (15 connections) — `server/app/lifespan_event_subscriptions.py`
- **subscribe_npc_dialogue_events()** (14 connections) — `server/app/lifespan_event_subscriptions.py`
- **subscribe_room_occupants_refresh()** (9 connections) — `server/app/lifespan_event_subscriptions.py`
- **asyncio** (8 connections)
- **container_context()** (7 connections) — `server/commands/scripted_action_support.py`
- **_npc_dialogue_handler()** (7 connections) — `server/tests/unit/app/test_lifespan_event_subscriptions.py`
- **_opens()** (6 connections) — `server/tests/unit/app/test_lifespan_event_subscriptions.py`
- **test_a_player_who_already_moved_on_is_not_spoken_to()** (5 connections) — `server/tests/unit/app/test_lifespan_event_subscriptions.py`
- **test_an_npc_that_speaks_first_opens_its_dialogue_with_the_entering_player()** (5 connections) — `server/tests/unit/app/test_lifespan_event_subscriptions.py`
- **test_quest_log_updated_event_envelope_shape()** (5 connections) — `server/tests/unit/app/test_lifespan_event_subscriptions.py`
- **test_re_entering_mid_conversation_does_not_restart_it()** (5 connections) — `server/tests/unit/app/test_lifespan_event_subscriptions.py`
- **npc_instance_in_room()** (4 connections) — `server/commands/quest_commands.py`
- **test_quest_completed_invalid_player_id_logs_warning()** (4 connections) — `server/tests/unit/app/test_lifespan_event_subscriptions.py`
- **test_quest_completed_missing_services_skips_push()** (4 connections) — `server/tests/unit/app/test_lifespan_event_subscriptions.py`
- **test_quest_gated_exits_read_progress_through_the_quest_service()** (4 connections) — `server/tests/unit/app/test_lifespan_event_subscriptions.py`
- **test_subscribe_room_occupants_refresh_broadcasts_on_event()** (4 connections) — `server/tests/unit/app/test_lifespan_event_subscriptions.py`
- **test_room_occupants_refresh_no_running_loop_returns_silently()** (3 connections) — `server/tests/unit/app/test_lifespan_event_subscriptions.py`
- **test_no_quest_service_leaves_no_reader_wired()** (2 connections) — `server/tests/unit/app/test_lifespan_event_subscriptions.py`
- **test_subscribe_room_occupants_refresh_skips_without_event_bus()** (2 connections) — `server/tests/unit/app/test_lifespan_event_subscriptions.py`
- **UUID** (2 connections)
- **_DialogueHandler** (1 connections)
- **NPCOpensDialogue** (1 connections)
- *... and 10 more nodes in this community*

## Relationships

- [lifespan_startup.py](lifespan_startup.py.md) (6 shared connections)
- [test_talk_command.py](test_talk_command.py.md) (4 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (4 shared connections)
- [QuestService](QuestService.md) (4 shared connections)
- [.container](container.md) (3 shared connections)
- [set_quest_activity_reader](set_quest_activity_reader.md) (3 shared connections)
- [ConnectionManager](ConnectionManager.md) (2 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (2 shared connections)
- [test_scripted_actions.py](test_scripted_actions.py.md) (2 shared connections)
- [test_combat_death_handler.py](test_combat_death_handler.py.md) (2 shared connections)
- [test_scripted_action_support.py](test_scripted_action_support.py.md) (1 shared connections)
- [CombatDeathHandler](CombatDeathHandler.md) (1 shared connections)

## Source Files

- `server/app/lifespan_event_subscriptions.py`
- `server/commands/quest_commands.py`
- `server/commands/scripted_action_support.py`
- `server/tests/unit/app/test_lifespan_event_subscriptions.py`
- `server/tests/unit/services/test_combat_death_handler.py`

## Audit Trail

- EXTRACTED: 93 (83%)
- INFERRED: 19 (17%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*