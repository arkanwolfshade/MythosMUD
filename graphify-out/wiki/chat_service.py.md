# chat_service.py

> 226 nodes

## Key Concepts

- **chat_service.py** (44 connections) — `server/game/chat_service.py`
- **chat_message_senders.py** (37 connections) — `server/game/chat_message_senders.py`
- **test_chat_nats_publisher.py** (35 connections) — `server/tests/unit/game/test_chat_nats_publisher.py`
- **chat_channel_message_senders.py** (34 connections) — `server/game/chat_channel_message_senders.py`
- **chat_nats_publisher.py** (34 connections) — `server/game/chat_nats_publisher.py`
- **ChatMessage** (30 connections) — `server/game/chat_message.py`
- **ChatSendServices** (25 connections) — `server/game/chat_channel_message_senders.py`
- **_message()** (24 connections) — `server/tests/unit/game/test_chat_nats_publisher.py`
- **chat_message.py** (23 connections) — `server/game/chat_message.py`
- **publish_chat_message_to_nats()** (22 connections) — `server/game/chat_nats_publisher.py`
- **test_chat_validator.py** (21 connections) — `server/tests/unit/game/test_chat_validator.py`
- **send_whisper_message()** (16 connections) — `server/game/chat_channel_message_senders.py`
- **send_system_message()** (15 connections) — `server/game/chat_channel_message_senders.py`
- **create_and_log_chat_message()** (15 connections) — `server/game/chat_message_helpers.py`
- **ChatPlayerView** (13 connections) — `server/game/chat_channel_message_senders.py`
- **send_global_message()** (13 connections) — `server/game/chat_channel_message_senders.py`
- **build_nats_subject()** (13 connections) — `server/game/chat_nats_publisher.py`
- **test_chat_message_helpers.py** (13 connections) — `server/tests/unit/game/test_chat_message_helpers.py`
- **ChatLogger** (12 connections) — `server/game/chat_channel_message_senders.py`
- **validate_chat_message()** (12 connections) — `server/game/chat_validator.py`
- **chat_message_helpers.py** (12 connections) — `server/game/chat_message_helpers.py`
- **chat_validation_helpers.py** (12 connections) — `server/game/chat_validation_helpers.py`
- **ChatUserManager** (11 connections) — `server/game/chat_channel_message_senders.py`
- **store_message_in_room_history()** (11 connections) — `server/game/chat_message_helpers.py`
- **send_party_message()** (11 connections) — `server/game/chat_message_senders.py`
- *... and 201 more nodes in this community*

## Relationships

- [ChatService](ChatService.md) (18 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (17 shared connections)
- [test_chat_message_senders.py](test_chat_message_senders.py.md) (15 shared connections)
- [test_chat_npc_system.py](test_chat_npc_system.py.md) (11 shared connections)
- [NpcDisposition](NpcDisposition.md) (10 shared connections)
- [UUID](UUID.md) (9 shared connections)
- [test_chat_pose_helpers.py](test_chat_pose_helpers.py.md) (7 shared connections)
- [NATSMessageHandler](NATSMessageHandler.md) (6 shared connections)
- [test_nats_message_handler.py](test_nats_message_handler.py.md) (6 shared connections)
- [GameClientV2.tsx](GameClientV2.tsx.md) (3 shared connections)
- [NATSMessageSubscriptionMixin](NATSMessageSubscriptionMixin.md) (2 shared connections)
- [NATSSubjectManager](NATSSubjectManager.md) (2 shared connections)

## Source Files

- `server/game/chat_channel_message_senders.py`
- `server/game/chat_message.py`
- `server/game/chat_message_helpers.py`
- `server/game/chat_message_senders.py`
- `server/game/chat_nats_publisher.py`
- `server/game/chat_service.py`
- `server/game/chat_validation_helpers.py`
- `server/game/chat_validator.py`
- `server/tests/unit/game/test_chat_message_helpers.py`
- `server/tests/unit/game/test_chat_message_senders.py`
- `server/tests/unit/game/test_chat_nats_publisher.py`
- `server/tests/unit/game/test_chat_validator.py`

## Audit Trail

- EXTRACTED: 585 (95%)
- INFERRED: 28 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*