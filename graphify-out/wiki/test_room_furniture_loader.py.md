# test_room_furniture_loader.py

> 33 nodes

## Key Concepts

- **test_room_furniture_loader.py** (29 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **FakePersistence** (13 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **FakeStartupPersistence** (11 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **_foyer()** (11 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **initialize_room_furniture()** (10 connections) — `server/services/room_furniture_loader.py`
- **test_initialize_room_furniture_survives_database_error()** (8 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **test_skips_template_rooms_bad_entries_and_non_container_prototypes()** (8 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **test_undeclared_furniture_container_is_kept()** (8 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **asyncio** (8 connections)
- **PrototypeRegistry** (8 connections)
- **test_creates_missing_furniture_container()** (7 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **test_initialize_room_furniture_warms_cache_and_syncs()** (7 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **test_refreshes_existing_container_from_prototype_without_touching_items()** (7 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **test_up_to_date_container_is_left_alone()** (7 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **_room()** (6 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **registry()** (5 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **test_initialize_room_furniture_skips_without_registry()** (5 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **_prototype()** (3 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **.create_container()** (2 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **.update_container()** (2 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **.__init__()** (2 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **.list_rooms()** (2 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **.warmup_room_cache()** (2 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- **UUID** (2 connections)
- **.get_containers_by_room_id()** (1 connections) — `server/tests/unit/services/test_room_furniture_loader.py`
- *... and 8 more nodes in this community*

## Relationships

- [room_furniture_loader.py](room_furniture_loader.py.md) (10 shared connections)
- [resolve_weapon_attack_from_equipped](resolve_weapon_attack_from_equipped.md) (10 shared connections)
- [Room](Room.md) (4 shared connections)
- [DatabaseError](DatabaseError.md) (4 shared connections)
- [ContainerData](ContainerData.md) (3 shared connections)
- [ItemPrototypeModel](ItemPrototypeModel.md) (3 shared connections)
- [lifespan.py](lifespan.py.md) (2 shared connections)
- [event_types.py](event_types.py.md) (1 shared connections)
- [ContainerCreateParams](ContainerCreateParams.md) (1 shared connections)

## Source Files

- `server/services/room_furniture_loader.py`
- `server/tests/unit/services/test_room_furniture_loader.py`

## Audit Trail

- EXTRACTED: 97 (88%)
- INFERRED: 13 (12%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*