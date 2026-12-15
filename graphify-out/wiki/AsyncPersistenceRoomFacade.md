# AsyncPersistenceRoomFacade

> 15 nodes

## Key Concepts

- **AsyncPersistenceRoomFacade** (13 connections) — `server/async_persistence_room_facade.py`
- **Delegate to room loader; exposed for unit tests.** (8 connections) — `server/async_persistence_room_facade.py`
- **._build_room_objects()** (4 connections) — `server/async_persistence_room_facade.py`
- **._parse_exits_json()** (3 connections) — `server/async_persistence_room_facade.py`
- **._process_combined_rows()** (3 connections) — `server/async_persistence_room_facade.py`
- **._process_exits_for_room()** (3 connections) — `server/async_persistence_room_facade.py`
- **._process_room_rows()** (3 connections) — `server/async_persistence_room_facade.py`
- **._query_rooms_with_exits_async()** (3 connections) — `server/async_persistence_room_facade.py`
- **ProcessedRoomData** (3 connections)
- **._generate_room_id_from_zone_data()** (2 connections) — `server/async_persistence_room_facade.py`
- **._process_exit_rows()** (2 connections) — `server/async_persistence_room_facade.py`
- **ExitJsonEntry** (2 connections)
- **RoomLoadResult** (1 connections)
- **AsyncSession** (1 connections)
- **Mixin: lazy room-cache load and loader delegation for unit tests.** (1 connections) — `server/async_persistence_room_facade.py`

## Relationships

- [DatabaseError](DatabaseError.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (1 shared connections)

## Source Files

- `server/async_persistence_room_facade.py`

## Audit Trail

- EXTRACTED: 28 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*