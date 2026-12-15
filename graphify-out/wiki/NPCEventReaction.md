# NPCEventReaction

> 88 nodes

## Key Concepts

- **NPCEventReaction** (23 connections) — `server/npc/event_reaction_system.py`
- **register_default_reactions_for_npc()** (23 connections) — `server/npc/npc_default_reactions.py`
- **test_event_reaction_speech.py** (19 connections) — `server/tests/unit/npc/test_event_reaction_speech.py`
- **test_npc_default_reactions.py** (17 connections) — `server/tests/unit/npc/test_npc_default_reactions.py`
- **PlayerEnteredRoom** (16 connections)
- **NPCEventReactionTemplates** (15 connections) — `server/npc/event_reaction_system.py`
- **npc_default_reactions.py** (12 connections) — `server/npc/npc_default_reactions.py`
- **test_gesture_reactions_go_out_as_emotes_not_speech()** (7 connections) — `server/tests/unit/npc/test_event_reaction_speech.py`
- **_registered()** (7 connections) — `server/tests/unit/npc/test_npc_default_reactions.py`
- **patch** (7 connections)
- **.player_entered_room_greeting()** (6 connections) — `server/npc/event_reaction_system.py`
- **.player_left_room_farewell()** (6 connections) — `server/npc/event_reaction_system.py`
- **.player_spoke_response()** (6 connections) — `server/npc/event_reaction_system.py`
- **Any** (6 connections)
- **.npc_attacked_retaliation()** (5 connections) — `server/npc/event_reaction_system.py`
- **test_farewell_and_spoke_reactions_schedule_speech()** (5 connections) — `server/tests/unit/npc/test_event_reaction_speech.py`
- **test_greeting_reaction_schedules_npc_speech()** (5 connections) — `server/tests/unit/npc/test_event_reaction_speech.py`
- **test_greeting_reaction_skips_unknown_room()** (5 connections) — `server/tests/unit/npc/test_event_reaction_speech.py`
- **test_handle_event_respects_cooldown()** (5 connections) — `server/tests/unit/npc/test_event_reaction_speech.py`
- **test_register_handle_event_and_stats()** (5 connections) — `server/tests/unit/npc/test_event_reaction_speech.py`
- **.execute()** (4 connections) — `server/npc/event_reaction_system.py`
- **.__init__()** (4 connections) — `server/npc/event_reaction_system.py`
- **.should_trigger()** (4 connections) — `server/npc/event_reaction_system.py`
- **._get_npc_context()** (4 connections) — `server/npc/event_reaction_system.py`
- **._handle_event()** (4 connections) — `server/npc/event_reaction_system.py`
- *... and 63 more nodes in this community*

## Relationships

- [NPCBase](NPCBase.md) (19 shared connections)
- [CorruptionTier](CorruptionTier.md) (9 shared connections)
- [FakeDatabase](FakeDatabase.md) (1 shared connections)
- [test_message_category_invariants.py](test_message_category_invariants.py.md) (1 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (1 shared connections)
- [test_aggression.py](test_aggression.py.md) (1 shared connections)
- [event_types.py](event_types.py.md) (1 shared connections)

## Source Files

- `server/npc/event_reaction_system.py`
- `server/npc/npc_default_reactions.py`
- `server/tests/unit/npc/test_event_reaction_speech.py`
- `server/tests/unit/npc/test_npc_default_reactions.py`

## Audit Trail

- EXTRACTED: 163 (88%)
- INFERRED: 22 (12%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*