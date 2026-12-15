# test_nats_message_handler_chat.py

> 17 nodes

## Key Concepts

- **test_nats_message_handler_chat.py** (45 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **Test _validate_chat_message_fields raises TypeError for invalid types.** (4 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **test_convert_ids_to_uuids_uuid_objects()** (2 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **test_extract_chat_message_fields_system_target_id()** (2 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **test_should_echo_to_sender_no_targets_not_notified()** (2 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **test_should_echo_to_sender_not_chat_message()** (2 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **test_should_echo_to_sender_with_targets()** (2 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **test_validate_chat_message_fields_content_type_error()** (2 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **test_validate_chat_message_fields_sender_id_type_error()** (2 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **test_validate_chat_message_fields_sender_name_type_error()** (2 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **test_validate_chat_message_fields_type_errors()** (2 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **Unit tests for NATS message handler chat and messaging. Tests chat field…** (1 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **Personal system chat maps target_id to target_player_id and keeps speaker_kind.** (1 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **Test _convert_ids_to_uuids handles UUID objects.** (1 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **Test _should_echo_to_sender returns False for non-chat messages.** (1 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **Test _should_echo_to_sender returns True when targets exist.** (1 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`
- **Test _should_echo_to_sender returns True when no targets but not notified.** (1 connections) — `server/tests/unit/realtime/test_nats_message_handler_chat.py`

## Relationships

- [asyncio](asyncio.md) (9 shared connections)
- [NATSMessageHandler](NATSMessageHandler.md) (5 shared connections)
- [NpcDisposition](NpcDisposition.md) (1 shared connections)
- [test_nats_message_handler.py](test_nats_message_handler.py.md) (1 shared connections)
- [test_get_player_lucidity_tier_default](test_get_player_lucidity_tier_default.md) (1 shared connections)
- [test_extract_chat_message_fields_whisper_target_id](test_extract_chat_message_fields_whisper_target_id.md) (1 shared connections)
- [test_extract_chat_message_fields](test_extract_chat_message_fields.md) (1 shared connections)
- [test_build_chat_event_includes_speaker_kind](test_build_chat_event_includes_speaker_kind.md) (1 shared connections)
- [test_process_message_with_retry_failure](test_process_message_with_retry_failure.md) (1 shared connections)
- [test_broadcast_by_channel_type_exception](test_broadcast_by_channel_type_exception.md) (1 shared connections)
- [test_send_messages_to_players_no_original_content](test_send_messages_to_players_no_original_content.md) (1 shared connections)
- [test_should_echo_to_sender_not_echo_channel](test_should_echo_to_sender_not_echo_channel.md) (1 shared connections)

## Source Files

- `server/tests/unit/realtime/test_nats_message_handler_chat.py`

## Audit Trail

- EXTRACTED: 54 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*