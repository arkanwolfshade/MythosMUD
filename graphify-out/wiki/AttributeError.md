# AttributeError

> 217 nodes

## Key Concepts

- **build_event()** (87 connections) — `server/realtime/envelope.py`
- **AttributeError** (47 connections)
- **websocket_room_updates.py** (40 connections) — `server/realtime/websocket_room_updates.py`
- **test_websocket_room_updates.py** (37 connections) — `server/tests/unit/realtime/test_websocket_room_updates.py`
- **envelope.py** (36 connections) — `server/realtime/envelope.py`
- **test_envelope.py** (33 connections) — `server/tests/unit/realtime/test_envelope.py`
- **broadcast_room_update()** (26 connections) — `server/realtime/websocket_room_updates.py`
- **room_update_event_builder.py** (25 connections) — `server/realtime/room_update_event_builder.py`
- **build_room_update_event()** (22 connections) — `server/realtime/room_update_event_builder.py`
- **room_viewer_fanout.py** (22 connections) — `server/realtime/room_viewer_fanout.py`
- **asyncio** (21 connections)
- **rest_countdown_task.py** (18 connections) — `server/commands/rest_countdown_task.py`
- **phantom_visibility.py** (15 connections) — `server/services/phantom_visibility.py`
- **get_npc_occupants()** (14 connections) — `server/realtime/websocket_room_updates.py`
- **get_viewer_phantom_occupants()** (13 connections) — `server/services/phantom_visibility.py`
- **send_personalized_room_events()** (12 connections) — `server/realtime/room_viewer_fanout.py`
- **get_player_occupants()** (12 connections) — `server/realtime/websocket_room_updates.py`
- **room_has_hallucinating_viewer()** (10 connections) — `server/services/phantom_visibility.py`
- **RoomOccupancyPayload** (9 connections) — `server/realtime/room_update_event_builder.py`
- **send_personalized_occupants_update()** (9 connections) — `server/realtime/room_viewer_fanout.py`
- **test_phantom_visibility.py** (9 connections) — `server/tests/unit/services/test_phantom_visibility.py`
- **UUIDEncoder** (8 connections) — `server/realtime/envelope.py`
- **connection_manager_from_running_app()** (8 connections) — `server/realtime/running_app.py`
- **_looks_like_player_uuid()** (8 connections) — `server/realtime/websocket_room_updates.py`
- **test_websocket_room_updates_build_event.py** (8 connections) — `server/tests/unit/realtime/test_websocket_room_updates_build_event.py`
- *... and 192 more nodes in this community*

## Relationships

- [enhanced_logging_config.py](enhanced_logging_config.py.md) (31 shared connections)
- [NpcDisposition](NpcDisposition.md) (27 shared connections)
- [ErrorType](ErrorType.md) (9 shared connections)
- [ConnectionManager](ConnectionManager.md) (9 shared connections)
- [event_handler.py](event_handler.py.md) (8 shared connections)
- [get_hallucinated_exits](get_hallucinated_exits.md) (6 shared connections)
- [ContainerComponent](ContainerComponent.md) (5 shared connections)
- [test_room_renderer.py](test_room_renderer.py.md) (5 shared connections)
- [MessageCategory](MessageCategory.md) (5 shared connections)
- [event_types.py](event_types.py.md) (5 shared connections)
- [admin_teleport_utils.py](admin_teleport_utils.py.md) (4 shared connections)
- [resolve_lazy_attr](resolve_lazy_attr.md) (4 shared connections)

## Source Files

- `server/commands/rest_countdown_task.py`
- `server/realtime/envelope.py`
- `server/realtime/room_update_event_builder.py`
- `server/realtime/room_viewer_fanout.py`
- `server/realtime/running_app.py`
- `server/realtime/websocket_handler_commands.py`
- `server/realtime/websocket_room_updates.py`
- `server/services/phantom_visibility.py`
- `server/tests/unit/realtime/test_envelope.py`
- `server/tests/unit/realtime/test_websocket_room_updates.py`
- `server/tests/unit/realtime/test_websocket_room_updates_build_event.py`
- `server/tests/unit/services/test_phantom_visibility.py`

## Audit Trail

- EXTRACTED: 541 (89%)
- INFERRED: 69 (11%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*