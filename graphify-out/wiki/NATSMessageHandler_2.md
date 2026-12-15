# NATSMessageHandler

> 9 nodes

## Key Concepts

- **NATSMessageHandler** (6 connections)
- **test_a_targeted_emote_is_delivered_to_its_target_not_the_room()** (4 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **test_a_targeted_say_is_delivered_to_its_target_not_the_room()** (3 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **test_extract_chat_message_fields_private_emote_target_id()** (3 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **test_extract_chat_message_fields_private_npc_say_target_id()** (3 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **test_extract_chat_message_fields_public_emote_has_no_target()** (2 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **A private NPC emote (#1103) maps target_id to target_player_id like whisper and…** (1 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **#1103: an emote with a target takes the personal path; one without still goes…** (1 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **A private NPC say (#1107) maps target_id to target_player_id like a private…** (1 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`

## Relationships

- [test_nats_message_handler_chat.py](test_nats_message_handler_chat.py.md) (5 shared connections)
- [asyncio](asyncio.md) (2 shared connections)
- [test_message_category_invariants.py](test_message_category_invariants.py.md) (1 shared connections)

## Source Files

- `server/tests/unit/realtime/test_nats_message_handler_chat.py`

## Audit Trail

- EXTRACTED: 15 (94%)
- INFERRED: 1 (6%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*