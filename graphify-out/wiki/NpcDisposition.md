# NpcDisposition

> 298 nodes

## Key Concepts

- **NpcDisposition** (86 connections) — `server/constants/npc_disposition.py`
- **npc_disposition.py** (47 connections) — `server/constants/npc_disposition.py`
- **combat_attack.py** (40 connections) — `server/commands/combat_attack.py`
- **nats_message_handler.py** (40 connections) — `server/realtime/nats_message_handler.py`
- **test_chat_segments.py** (34 connections) — `server/tests/unit/realtime/test_chat_segments.py`
- **event_handlers.py** (32 connections) — `server/realtime/event_handlers.py`
- **message_segments.py** (30 connections) — `server/constants/message_segments.py`
- **npc_name_segment()** (27 connections) — `server/constants/message_segments.py`
- **npc_event_handlers.py** (27 connections) — `server/realtime/npc_event_handlers.py`
- **user_manager.py** (25 connections) — `server/services/user_manager.py`
- **message_formatters.py** (22 connections) — `server/realtime/message_formatters.py`
- **CombatBroadcastMixin** (20 connections) — `server/services/combat_messaging/combat_broadcasts.py`
- **message_with_segments()** (20 connections) — `server/constants/message_segments.py`
- **message_builders.py** (20 connections) — `server/realtime/message_builders.py`
- **nats_message_handler_base.py** (20 connections) — `server/realtime/nats_message_handler_base.py`
- **combat_broadcasts.py** (20 connections) — `server/services/combat_messaging/combat_broadcasts.py`
- **nats_message_handler_processing.py** (19 connections) — `server/realtime/nats_message_handler_processing.py`
- **format_message_content()** (18 connections) — `server/realtime/message_formatters.py`
- **get_npc_disposition_from_instance()** (17 connections) — `server/utils/npc_disposition_lookup.py`
- **npc_disposition_lookup.py** (17 connections) — `server/utils/npc_disposition_lookup.py`
- **MessageSegment** (16 connections) — `server/constants/message_segments.py`
- **message_filtering.py** (16 connections) — `server/realtime/message_filtering.py`
- **test_message_formatters.py** (16 connections) — `server/tests/unit/realtime/test_message_formatters.py`
- **_execute_combat_action()** (15 connections) — `server/commands/combat_attack.py`
- **test_npc_disposition_wire.py** (15 connections) — `server/tests/unit/realtime/test_npc_disposition_wire.py`
- *... and 273 more nodes in this community*

## Relationships

- [enhanced_logging_config.py](enhanced_logging_config.py.md) (57 shared connections)
- [AttributeError](AttributeError.md) (27 shared connections)
- [event_handler.py](event_handler.py.md) (25 shared connections)
- [test_nats_message_handler.py](test_nats_message_handler.py.md) (19 shared connections)
- [SuccessLevel](SuccessLevel.md) (17 shared connections)
- [test_npc_combat_integration_join.py](test_npc_combat_integration_join.py.md) (15 shared connections)
- [get_hallucinated_exits](get_hallucinated_exits.md) (13 shared connections)
- [OccupantFormatter](OccupantFormatter.md) (13 shared connections)
- [MessageCategory](MessageCategory.md) (12 shared connections)
- [EventHandler](EventHandler.md) (12 shared connections)
- [.state](state.md) (11 shared connections)
- [models/combat.py](models-combat.py.md) (11 shared connections)

## Source Files

- `server/app/game_tick_counter.py`
- `server/commands/combat_attack.py`
- `server/constants/message_segments.py`
- `server/constants/npc_disposition.py`
- `server/realtime/dead_letter_queue.py`
- `server/realtime/event_handlers.py`
- `server/realtime/message_builders.py`
- `server/realtime/message_filtering.py`
- `server/realtime/message_formatters.py`
- `server/realtime/nats_message_handler.py`
- `server/realtime/nats_message_handler_base.py`
- `server/realtime/nats_message_handler_broadcast.py`
- `server/realtime/nats_message_handler_processing.py`
- `server/realtime/nats_retry_handler.py`
- `server/realtime/npc_event_handlers.py`
- `server/services/combat_messaging/combat_broadcasts.py`
- `server/services/user_manager.py`
- `server/tests/unit/commands/test_combat_attack_segments.py`
- `server/tests/unit/constants/test_message_segments.py`
- `server/tests/unit/realtime/test_chat_segments.py`

## Audit Trail

- EXTRACTED: 870 (91%)
- INFERRED: 87 (9%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*