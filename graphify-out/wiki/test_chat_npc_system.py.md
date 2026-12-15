# test_chat_npc_system.py

> 70 nodes

## Key Concepts

- **test_chat_npc_system.py** (49 connections) — `server/tests/unit/game/test_chat_npc_system.py`
- **chat_npc_system.py** (39 connections) — `server/game/chat_npc_system.py`
- **asyncio** (19 connections)
- **_mock_chat_service()** (17 connections) — `server/tests/unit/game/test_chat_npc_system.py`
- **send_npc_room_message()** (13 connections) — `server/game/chat_npc_system.py`
- **send_npc_say_to_room()** (13 connections) — `server/game/chat_npc_system.py`
- **UUID** (13 connections)
- **send_fake_npc_whisper()** (12 connections) — `server/game/chat_npc_system.py`
- **send_personal_system_message()** (12 connections) — `server/game/chat_npc_system.py`
- **deliver_npc_room_speech()** (11 connections) — `server/game/chat_npc_system.py`
- **deliver_personal_quest()** (11 connections) — `server/game/chat_npc_system.py`
- **deliver_fake_npc_whisper()** (10 connections) — `server/game/chat_npc_system.py`
- **set_chat_service_for_npc_system()** (10 connections) — `server/game/chat_npc_system.py`
- **deliver_npc_room_message()** (9 connections) — `server/game/chat_npc_system.py`
- **schedule_npc_room_message()** (9 connections) — `server/game/chat_npc_system.py`
- **_ChatDeliveryService** (8 connections) — `server/game/chat_npc_system.py`
- **npc_sender_id()** (8 connections) — `server/game/chat_npc_system.py`
- **test_deliver_when_chat_service_unwired()** (7 connections) — `server/tests/unit/game/test_chat_npc_system.py`
- **schedule_coro()** (6 connections) — `server/game/chat_npc_system.py`
- **test_a_private_npc_line_is_logged_as_private_not_as_public_room_chat()** (6 connections) — `server/tests/unit/game/test_chat_npc_system.py`
- **test_deliver_npc_room_speech_uses_registered_name()** (6 connections) — `server/tests/unit/game/test_chat_npc_system.py`
- **test_send_fake_npc_whisper_targets_player_as_whisper()** (6 connections) — `server/tests/unit/game/test_chat_npc_system.py`
- **test_send_npc_say_to_room_publishes_say_with_npc_name()** (6 connections) — `server/tests/unit/game/test_chat_npc_system.py`
- **schedule_personal_quest()** (5 connections) — `server/game/chat_npc_system.py`
- **test_a_private_npc_emote_carries_its_target_and_stays_out_of_room_history()** (5 connections) — `server/tests/unit/game/test_chat_npc_system.py`
- *... and 45 more nodes in this community*

## Relationships

- [chat_service.py](chat_service.py.md) (11 shared connections)
- [schedule_npc_room_speech](schedule_npc_room_speech.md) (9 shared connections)
- [hallucinations.py](hallucinations.py.md) (7 shared connections)
- [NpcDisposition](NpcDisposition.md) (6 shared connections)
- [quest_chat_notify.py](quest_chat_notify.py.md) (5 shared connections)
- [_reset_chat_npc_wiring](_reset_chat_npc_wiring.md) (4 shared connections)
- [test_talk_command.py](test_talk_command.py.md) (3 shared connections)
- [test_scripted_actions.py](test_scripted_actions.py.md) (3 shared connections)
- [NATSMessageHandler](NATSMessageHandler.md) (3 shared connections)
- [event_types.py](event_types.py.md) (3 shared connections)
- [test_admin_setlucidity_command.py](test_admin_setlucidity_command.py.md) (2 shared connections)
- [game_tick_lucidity_drain.py](game_tick_lucidity_drain.py.md) (2 shared connections)

## Source Files

- `server/game/chat_npc_system.py`
- `server/tests/unit/game/test_chat_npc_system.py`

## Audit Trail

- EXTRACTED: 237 (100%)
- INFERRED: 1 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*