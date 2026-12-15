# schedule_npc_room_speech

> 16 nodes

## Key Concepts

- **schedule_npc_room_speech()** (11 connections) — `server/game/chat_npc_system.py`
- **subscribe_npc_spoke_to_chat()** (9 connections) — `server/game/chat_npc_system.py`
- **_on_npc_spoke()** (5 connections) — `server/game/chat_npc_system.py`
- **test_npc_spoke_handler_schedules_room_speech()** (5 connections) — `server/tests/unit/game/test_chat_npc_system.py`
- **_schedule_room_line()** (4 connections) — `server/npc/event_reaction_system.py`
- **emit_quest_npc_say()** (3 connections) — `server/game/quest/quest_chat_notify.py`
- **test_subscribe_npc_spoke_to_chat_once()** (3 connections) — `server/tests/unit/game/test_chat_npc_system.py`
- **NPCSpoke** (2 connections)
- **EventBus** (1 connections)
- **Schedule NPC room speech from sync code (reactions, integration).** (1 connections) — `server/game/chat_npc_system.py`
- **Bridge NPCSpoke events into ChatService room say (say-shaped).** (1 connections) — `server/game/chat_npc_system.py`
- **Subscribe once so NPCSpoke publishes become room chat lines.** (1 connections) — `server/game/chat_npc_system.py`
- **Room say-shaped NPC line for quest ask/turnin.** (1 connections) — `server/game/quest/quest_chat_notify.py`
- **Send an NPC's line to its room as speech, or as an emote ("<NPC> <message>")…** (1 connections) — `server/npc/event_reaction_system.py`
- **NPCSpoke bridge schedules say-shaped room speech; skips whisper.** (1 connections) — `server/tests/unit/game/test_chat_npc_system.py`
- **NPCSpoke subscription is one-shot.** (1 connections) — `server/tests/unit/game/test_chat_npc_system.py`

## Relationships

- [test_chat_npc_system.py](test_chat_npc_system.py.md) (9 shared connections)
- [CorruptionTier](CorruptionTier.md) (2 shared connections)
- [quest_chat_notify.py](quest_chat_notify.py.md) (2 shared connections)
- [NPCBase](NPCBase.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (2 shared connections)
- [test_lifespan_event_subscriptions.py](test_lifespan_event_subscriptions.py.md) (1 shared connections)

## Source Files

- `server/game/chat_npc_system.py`
- `server/game/quest/quest_chat_notify.py`
- `server/npc/event_reaction_system.py`
- `server/tests/unit/game/test_chat_npc_system.py`

## Audit Trail

- EXTRACTED: 31 (91%)
- INFERRED: 3 (9%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*