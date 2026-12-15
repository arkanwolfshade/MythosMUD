# RoomCacheLoader

> 65 nodes

## Key Concepts

- **async_persistence_room_loader.py** (23 connections) — `server/async_persistence_room_loader.py`
- **RoomCacheLoader** (21 connections) — `server/async_persistence_room_loader.py`
- **ProcessedRoomData** (16 connections) — `server/async_persistence_room_loader.py`
- **test_async_persistence_room_rest_location.py** (12 connections) — `server/tests/unit/infrastructure/test_async_persistence_room_rest_location.py`
- **RoomLoadResult** (10 connections) — `server/async_persistence_room_loader.py`
- **RoomInitPayload** (9 connections) — `server/async_persistence_room_loader.py`
- **.load()** (9 connections) — `server/async_persistence_room_loader.py`
- **._process_combined_rows()** (9 connections) — `server/async_persistence_room_loader.py`
- **generate_room_id()** (9 connections) — `server/world_loader.py`
- **._build_room_data_from_row()** (8 connections) — `server/async_persistence_room_loader.py`
- **._generate_room_id_from_zone_data()** (7 connections) — `server/async_persistence_room_loader.py`
- **ExitJsonEntry** (6 connections) — `server/async_persistence_room_loader.py`
- **TestGenerateRoomId** (6 connections) — `server/tests/unit/test_world_loader.py`
- **test_build_room_objects_carries_display_names()** (6 connections) — `server/tests/unit/infrastructure/test_async_persistence_room_rest_location.py`
- **test_build_room_objects_carries_map_coordinates()** (6 connections) — `server/tests/unit/infrastructure/test_async_persistence_room_rest_location.py`
- **test_build_room_objects_defaults_rest_location_false()** (6 connections) — `server/tests/unit/infrastructure/test_async_persistence_room_rest_location.py`
- **test_build_room_objects_promotes_rest_location_from_attributes()** (6 connections) — `server/tests/unit/infrastructure/test_async_persistence_room_rest_location.py`
- **test_build_room_objects_tolerates_missing_coordinates()** (6 connections) — `server/tests/unit/infrastructure/test_async_persistence_room_rest_location.py`
- **._build_room_objects()** (5 connections) — `server/async_persistence_room_loader.py`
- **.__init__()** (4 connections) — `server/async_persistence_room_loader.py`
- **._parse_exits_json()** (4 connections) — `server/async_persistence_room_loader.py`
- **._parse_zone_parts()** (4 connections) — `server/async_persistence_room_loader.py`
- **._process_exit_rows()** (4 connections) — `server/async_persistence_room_loader.py`
- **._process_exits_for_room()** (4 connections) — `server/async_persistence_room_loader.py`
- **_row_optional_float()** (4 connections) — `server/async_persistence_room_loader.py`
- *... and 40 more nodes in this community*

## Relationships

- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (6 shared connections)
- [test_async_persistence_room_loading.py](test_async_persistence_room_loading.py.md) (4 shared connections)
- [DatabaseError](DatabaseError.md) (4 shared connections)
- [validate_room_data](validate_room_data.md) (2 shared connections)
- [EventBus](EventBus.md) (2 shared connections)
- [test_database_extended.py](test_database_extended.py.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (2 shared connections)
- [event_types.py](event_types.py.md) (2 shared connections)
- [SchemaValidator](SchemaValidator.md) (1 shared connections)
- [Room](Room.md) (1 shared connections)
- [log_and_raise](log_and_raise.md) (1 shared connections)

## Source Files

- `server/async_persistence_room_loader.py`
- `server/tests/unit/infrastructure/test_async_persistence_room_rest_location.py`
- `server/tests/unit/test_world_loader.py`
- `server/world_loader.py`

## Audit Trail

- EXTRACTED: 130 (85%)
- INFERRED: 23 (15%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*