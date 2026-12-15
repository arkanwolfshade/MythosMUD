# MessageFilteringHelper

> 40 nodes

## Key Concepts

- **MessageFilteringHelper** (31 connections) — `server/realtime/message_filtering.py`
- **.__init__()** (7 connections) — `server/realtime/nats_message_handler.py`
- **.check_player_mute_status()** (6 connections) — `server/realtime/message_filtering.py`
- **.is_player_in_room()** (6 connections) — `server/realtime/message_filtering.py`
- **._should_include_target()** (6 connections) — `server/realtime/message_filtering.py`
- **._debug_dump_receiver_mute_cache()** (5 connections) — `server/realtime/message_filtering.py`
- **.filter_target_players()** (5 connections) — `server/realtime/message_filtering.py`
- **.get_player_room_from_online_players()** (4 connections) — `server/realtime/message_filtering.py`
- **.get_player_room_from_persistence()** (4 connections) — `server/realtime/message_filtering.py`
- **.is_player_muted_by_receiver()** (4 connections) — `server/realtime/message_filtering.py`
- **.is_player_muted_by_receiver_with_user_manager()** (4 connections) — `server/realtime/message_filtering.py`
- **.compare_canonical_rooms()** (3 connections) — `server/realtime/message_filtering.py`
- **.extract_chat_event_info()** (3 connections) — `server/realtime/message_filtering.py`
- **._get_user_manager()** (3 connections) — `server/realtime/message_filtering.py`
- **.__init__()** (3 connections) — `server/realtime/message_filtering.py`
- **._room_id_from_player_info()** (3 connections) — `server/realtime/message_filtering.py`
- **.should_apply_mute_check()** (3 connections) — `server/realtime/message_filtering.py`
- **._is_player_muted_by_receiver()** (3 connections) — `server/realtime/nats_message_handler_broadcast.py`
- **Any** (3 connections)
- **.collect_room_targets()** (2 connections) — `server/realtime/message_filtering.py`
- **UUID** (2 connections)
- **Extract information from chat event. Args: chat_event: Chat event dictionary…** (1 connections) — `server/realtime/message_filtering.py`
- **Determine if mute check should be applied for a channel. Args: channel: Channel…** (1 connections) — `server/realtime/message_filtering.py`
- **Compare two room IDs using canonical room ID resolution. Args: player_room_id:…** (1 connections) — `server/realtime/message_filtering.py`
- **Extract a valid current_room_id from an online_players cache entry.** (1 connections) — `server/realtime/message_filtering.py`
- *... and 15 more nodes in this community*

## Relationships

- [test_message_filtering.py](test_message_filtering.py.md) (7 shared connections)
- [NpcDisposition](NpcDisposition.md) (4 shared connections)
- [test_message_filtering_helpers.py](test_message_filtering_helpers.py.md) (2 shared connections)
- [NATSMessageHandler](NATSMessageHandler.md) (2 shared connections)
- [message_filtering_helper](message_filtering_helper.md) (1 shared connections)
- [NATSMessageSubscriptionMixin](NATSMessageSubscriptionMixin.md) (1 shared connections)
- [test_follow_commands_registry.py](test_follow_commands_registry.py.md) (1 shared connections)
- [NATSMessageBroadcastMixin](NATSMessageBroadcastMixin.md) (1 shared connections)
- [NATSRetryHandler](NATSRetryHandler.md) (1 shared connections)
- [DeadLetterQueue](DeadLetterQueue.md) (1 shared connections)
- [CircuitBreaker](CircuitBreaker.md) (1 shared connections)
- [EventHandler](EventHandler.md) (1 shared connections)

## Source Files

- `server/realtime/message_filtering.py`
- `server/realtime/nats_message_handler.py`
- `server/realtime/nats_message_handler_broadcast.py`

## Audit Trail

- EXTRACTED: 67 (88%)
- INFERRED: 9 (12%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*