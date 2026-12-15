# NATSMessageHandler

> 72 nodes

## Key Concepts

- **NATSMessageHandler** (33 connections) — `server/realtime/nats_message_handler.py`
- **lifespan_protocols.py** (30 connections) — `server/app/lifespan_protocols.py`
- **test_chat_event_category.py** (20 connections) — `server/tests/unit/realtime/test_chat_event_category.py`
- **_resolve_service()** (10 connections) — `server/app/lifespan_protocols.py`
- **test_fake_npc_whisper_and_real_whisper_get_the_same_category()** (10 connections) — `server/tests/unit/realtime/test_chat_event_category.py`
- **test_build_chat_event_tags_category_per_channel()** (8 connections) — `server/tests/unit/realtime/test_chat_event_category.py`
- **FastAPI** (8 connections)
- **.connection_manager()** (7 connections) — `server/realtime/nats_message_handler.py`
- **_CapturingNats** (6 connections) — `server/tests/unit/realtime/test_chat_event_category.py`
- **lifespan_connection_manager()** (6 connections) — `server/app/lifespan_protocols.py`
- **lifespan_task_registry()** (6 connections) — `server/app/lifespan_protocols.py`
- **_resolve_container_field()** (6 connections) — `server/app/lifespan_protocols.py`
- **_chat_event_data()** (6 connections) — `server/tests/unit/realtime/test_chat_event_category.py`
- **_container_attr()** (5 connections) — `server/app/lifespan_protocols.py`
- **lifespan_container()** (5 connections) — `server/app/lifespan_protocols.py`
- **lifespan_event_bus()** (5 connections) — `server/app/lifespan_protocols.py`
- **lifespan_memory_monitor()** (5 connections) — `server/app/lifespan_protocols.py`
- **lifespan_nats_handler()** (5 connections) — `server/app/lifespan_protocols.py`
- **lifespan_tick_scheduler()** (5 connections) — `server/app/lifespan_protocols.py`
- **test_build_chat_event_unknown_channel_has_no_category()** (5 connections) — `server/tests/unit/realtime/test_chat_event_category.py`
- **test_send_room_name_message_is_tagged_room_name()** (5 connections) — `server/tests/unit/realtime/test_chat_event_category.py`
- **_legacy_container_attr()** (4 connections) — `server/app/lifespan_protocols.py`
- **._subscribe_to_chat_subjects()** (4 connections) — `server/realtime/nats_message_handler.py`
- **._subscribe_to_standardized_chat_subjects()** (4 connections) — `server/realtime/nats_message_handler.py`
- **.start()** (3 connections) — `server/realtime/nats_message_handler.py`
- *... and 47 more nodes in this community*

## Relationships

- [ApplicationContainer](ApplicationContainer.md) (9 shared connections)
- [NpcDisposition](NpcDisposition.md) (8 shared connections)
- [chat_service.py](chat_service.py.md) (6 shared connections)
- [player_event_handlers.py](player_event_handlers.py.md) (5 shared connections)
- [MessageCategory](MessageCategory.md) (4 shared connections)
- [TaskRegistry](TaskRegistry.md) (3 shared connections)
- [MythosTickScheduler](MythosTickScheduler.md) (3 shared connections)
- [test_chat_npc_system.py](test_chat_npc_system.py.md) (3 shared connections)
- [MessageFilteringHelper](MessageFilteringHelper.md) (2 shared connections)
- [EventBus](EventBus.md) (2 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)
- [connection_initialization.py](connection_initialization.py.md) (2 shared connections)

## Source Files

- `server/app/lifespan_protocols.py`
- `server/realtime/nats_message_handler.py`
- `server/tests/unit/realtime/test_chat_event_category.py`

## Audit Trail

- EXTRACTED: 146 (87%)
- INFERRED: 21 (13%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*