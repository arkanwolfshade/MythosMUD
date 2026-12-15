# RoomService

> 327 nodes

## Key Concepts

- **RoomService** (99 connections) — `server/game/room_service.py`
- **ExplorationService** (76 connections) — `server/services/exploration_service.py`
- **maps.py** (66 connections) — `server/api/maps.py`
- **test_maps.py** (53 connections) — `server/tests/unit/api/test_maps.py`
- **test_exploration_service.py** (44 connections) — `server/tests/unit/services/test_exploration_service.py`
- **asyncio** (27 connections)
- **room_service.py** (26 connections) — `server/game/room_service.py`
- **map_minimap.py** (21 connections) — `server/api/map_minimap.py`
- **test_map_minimap_helpers.py** (20 connections) — `server/tests/unit/api/test_map_minimap_helpers.py`
- **MapZoneContext** (18 connections) — `server/api/map_helpers.py`
- **_prepare_ascii_map_context()** (18 connections) — `server/api/maps.py`
- **exploration_service.py** (18 connections) — `server/services/exploration_service.py`
- **asyncio** (18 connections)
- **generate_minimap_html()** (16 connections) — `server/api/map_minimap.py`
- **get_ascii_map()** (16 connections) — `server/api/maps.py`
- **get_ascii_minimap()** (16 connections) — `server/api/maps.py`
- **test_rooms_helpers_fetch_room_list.py** (16 connections) — `server/tests/unit/api/test_rooms_helpers_fetch_room_list.py`
- **_apply_exploration_filter_if_needed()** (13 connections) — `server/api/maps.py`
- **_run_set_map_origin()** (13 connections) — `server/api/maps.py`
- **set_map_origin()** (13 connections) — `server/api/maps.py`
- **apply_exploration_filter_if_needed()** (13 connections) — `server/api/rooms_helpers.py`
- **Any** (13 connections)
- **recalculate_coordinates()** (12 connections) — `server/api/maps.py`
- **_ensure_current_room_in_minimap_rooms()** (11 connections) — `server/api/map_minimap.py`
- **_ensure_coordinates_generated()** (11 connections) — `server/api/maps.py`
- *... and 302 more nodes in this community*

## Relationships

- [rooms.py](rooms.py.md) (63 shared connections)
- [User](User.md) (26 shared connections)
- [DatabaseError](DatabaseError.md) (20 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (17 shared connections)
- [test_map_helpers.py](test_map_helpers.py.md) (12 shared connections)
- [models/user.py](models-user.py.md) (12 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (11 shared connections)
- [_Request](_Request.md) (9 shared connections)
- [server/dependencies.py](server-dependencies.py.md) (8 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (4 shared connections)
- [AsciiMapRenderer](AsciiMapRenderer.md) (4 shared connections)
- [CoordinateGenerator](CoordinateGenerator.md) (4 shared connections)

## Source Files

- `server/api/map_helpers.py`
- `server/api/map_minimap.py`
- `server/api/maps.py`
- `server/api/rooms_helpers.py`
- `server/game/room_service.py`
- `server/schemas/maps/__init__.py`
- `server/schemas/maps/map.py`
- `server/services/exploration_service.py`
- `server/tests/unit/api/test_map_minimap_helpers.py`
- `server/tests/unit/api/test_maps.py`
- `server/tests/unit/api/test_rooms_exploration_filter.py`
- `server/tests/unit/api/test_rooms_helpers_fetch_room_list.py`
- `server/tests/unit/services/test_exploration_service.py`
- `server/tests/unit/test_dependency_injection.py`

## Audit Trail

- EXTRACTED: 804 (86%)
- INFERRED: 127 (14%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*