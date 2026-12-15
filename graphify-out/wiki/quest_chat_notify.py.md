# quest_chat_notify.py

> 28 nodes

## Key Concepts

- **quest_chat_notify.py** (20 connections) — `server/game/quest/quest_chat_notify.py`
- **schedule_personal_system()** (10 connections) — `server/game/chat_npc_system.py`
- **_goal_is_met()** (5 connections) — `server/game/quest/quest_chat_notify.py`
- **should_notify_quest_progress()** (5 connections) — `server/game/quest/quest_chat_notify.py`
- **UUID** (5 connections)
- **notify_quest_abandoned()** (4 connections) — `server/game/quest/quest_chat_notify.py`
- **notify_quest_completed()** (4 connections) — `server/game/quest/quest_chat_notify.py`
- **notify_quest_progress()** (4 connections) — `server/game/quest/quest_chat_notify.py`
- **notify_quest_started()** (4 connections) — `server/game/quest/quest_chat_notify.py`
- **_progress_has_any_value()** (4 connections) — `server/game/quest/quest_chat_notify.py`
- **Any** (4 connections)
- **_as_int()** (3 connections) — `server/game/quest/quest_chat_notify.py`
- **title_from_quest_result()** (3 connections) — `server/game/quest/quest_chat_notify.py`
- **quest_ask_npc_line()** (2 connections) — `server/game/quest/quest_chat_notify.py`
- **quest_turnin_npc_line()** (2 connections) — `server/game/quest/quest_chat_notify.py`
- **Schedule personal system chat from sync or async callers.** (1 connections) — `server/game/chat_npc_system.py`
- **Quest lifecycle and NPC quest-line chat helpers (issue #146 MVP). # group:…** (1 connections) — `server/game/quest/quest_chat_notify.py`
- **Template NPC speech when offering/starting a quest.** (1 connections) — `server/game/quest/quest_chat_notify.py`
- **Template NPC speech when accepting a turn-in.** (1 connections) — `server/game/quest/quest_chat_notify.py`
- **Extract quest title from a QuestService result message, if successful.** (1 connections) — `server/game/quest/quest_chat_notify.py`
- **Personal system chat when a quest becomes active.** (1 connections) — `server/game/quest/quest_chat_notify.py`
- **Personal system chat for milestone progress (first tick or goal newly met).** (1 connections) — `server/game/quest/quest_chat_notify.py`
- **Personal system chat when a quest completes.** (1 connections) — `server/game/quest/quest_chat_notify.py`
- **Personal system chat when a quest is abandoned.** (1 connections) — `server/game/quest/quest_chat_notify.py`
- **Coerce progress/config scalars to int; non-numeric becomes default.** (1 connections) — `server/game/quest/quest_chat_notify.py`
- *... and 3 more nodes in this community*

## Relationships

- [test_chat_npc_system.py](test_chat_npc_system.py.md) (5 shared connections)
- [schedule_npc_room_speech](schedule_npc_room_speech.md) (2 shared connections)
- [hallucinations.py](hallucinations.py.md) (1 shared connections)
- [.container](container.md) (1 shared connections)
- [quest_service.py](quest_service.py.md) (1 shared connections)

## Source Files

- `server/game/chat_npc_system.py`
- `server/game/quest/quest_chat_notify.py`

## Audit Trail

- EXTRACTED: 51 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*