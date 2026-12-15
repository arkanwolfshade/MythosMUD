# event_handler.py

> 80 nodes

## Key Concepts

- **NPCEventHandler** (39 connections) — `server/realtime/npc_event_handlers.py`
- **MessageBuilder** (35 connections) — `server/realtime/message_builders.py`
- **test_npc_event_handlers_segments.py** (18 connections) — `server/tests/unit/realtime/test_npc_event_handlers_segments.py`
- **.call()** (15 connections) — `server/realtime/circuit_breaker.py`
- **_named()** (9 connections) — `server/tests/unit/realtime/test_npc_event_handlers_segments.py`
- **._initialize_modules()** (8 connections) — `server/realtime/event_handler.py`
- **._get_next_sequence()** (8 connections) — `server/realtime/message_builders.py`
- **test_authored_spawn_text_stays_plain()** (8 connections) — `server/tests/unit/realtime/test_npc_event_handlers_segments.py`
- **._get_npc_spawn_message()** (7 connections) — `server/realtime/npc_event_handlers.py`
- **test_default_departure_line_styles_the_name_and_authored_text_does_not()** (7 connections) — `server/tests/unit/realtime/test_npc_event_handlers_segments.py`
- **test_default_spawn_line_styles_the_name()** (7 connections) — `server/tests/unit/realtime/test_npc_event_handlers_segments.py`
- **test_movement_into_the_room_styles_the_name_by_disposition()** (7 connections) — `server/tests/unit/realtime/test_npc_event_handlers_segments.py`
- **test_movement_out_of_the_room_styles_the_name_by_disposition()** (7 connections) — `server/tests/unit/realtime/test_npc_event_handlers_segments.py`
- **Any** (7 connections)
- **.handle_npc_left()** (6 connections) — `server/realtime/npc_event_handlers.py`
- **Any** (6 connections)
- **.build_occupants_update_message()** (5 connections) — `server/realtime/message_builders.py`
- **.create_player_entered_message()** (5 connections) — `server/realtime/message_builders.py`
- **.create_player_left_message()** (5 connections) — `server/realtime/message_builders.py`
- **._get_npc_departure_message()** (5 connections) — `server/realtime/npc_event_handlers.py`
- **._get_npc_instance()** (5 connections) — `server/realtime/npc_event_handlers.py`
- **.__init__()** (5 connections) — `server/realtime/npc_event_handlers.py`
- **._resolve_active_npc_instance()** (5 connections) — `server/realtime/npc_event_handlers.py`
- **._schedule_room_occupants_update()** (5 connections) — `server/realtime/npc_event_handlers.py`
- **asyncio** (5 connections)
- *... and 55 more nodes in this community*

## Relationships

- [NpcDisposition](NpcDisposition.md) (23 shared connections)
- [event_types.py](event_types.py.md) (13 shared connections)
- [player_event_handlers.py](player_event_handlers.py.md) (8 shared connections)
- [CircuitBreaker](CircuitBreaker.md) (8 shared connections)
- [event_handler.py](event_handler.py.md) (6 shared connections)
- [test_message_builders.py](test_message_builders.py.md) (4 shared connections)
- [test_room_system_message_categories.py](test_room_system_message_categories.py.md) (4 shared connections)
- [test_npc_event_handlers.py](test_npc_event_handlers.py.md) (3 shared connections)
- [AttributeError](AttributeError.md) (2 shared connections)
- [test_npc_event_handlers_helpers.py](test_npc_event_handlers_helpers.py.md) (2 shared connections)
- [HealthMonitor](HealthMonitor.md) (2 shared connections)
- [command_error](command_error.md) (2 shared connections)

## Source Files

- `server/realtime/circuit_breaker.py`
- `server/realtime/event_handler.py`
- `server/realtime/message_builders.py`
- `server/realtime/npc_event_handlers.py`
- `server/tests/unit/realtime/test_message_builders.py`
- `server/tests/unit/realtime/test_npc_event_handlers_segments.py`

## Audit Trail

- EXTRACTED: 174 (83%)
- INFERRED: 36 (17%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*