# ItemFactory

> 49 nodes

## Key Concepts

- **ItemFactory** (32 connections) — `server/game/items/item_factory.py`
- **test_room_item_seeder.py** (26 connections) — `server/tests/unit/services/test_room_item_seeder.py`
- **room_item_seeder.py** (21 connections) — `server/services/room_item_seeder.py`
- **seed_room_items()** (15 connections) — `server/services/room_item_seeder.py`
- **FakeRoomManager** (11 connections) — `server/tests/unit/services/test_room_item_seeder.py`
- **_room()** (10 connections) — `server/tests/unit/services/test_room_item_seeder.py`
- **FakePersistence** (9 connections) — `server/tests/unit/services/test_room_item_seeder.py`
- **initialize_room_items()** (9 connections) — `server/services/room_item_seeder.py`
- **RoomListPersistence** (7 connections) — `server/services/room_item_seeder.py`
- **test_startup_hook_never_fails_startup()** (7 connections) — `server/tests/unit/services/test_room_item_seeder.py`
- **test_startup_hook_seeds_cached_rooms()** (7 connections) — `server/tests/unit/services/test_room_item_seeder.py`
- **test_malformed_or_unknown_entries_are_skipped()** (6 connections) — `server/tests/unit/services/test_room_item_seeder.py`
- **RoomDropSink** (5 connections) — `server/services/room_item_seeder.py`
- **factory()** (5 connections) — `server/tests/unit/services/test_room_item_seeder.py`
- **test_one_bad_entry_does_not_block_the_rest()** (5 connections) — `server/tests/unit/services/test_room_item_seeder.py`
- **test_places_declared_item_on_the_floor()** (5 connections) — `server/tests/unit/services/test_room_item_seeder.py`
- **test_quantity_defaults_to_one()** (5 connections) — `server/tests/unit/services/test_room_item_seeder.py`
- **test_rooms_without_items_are_ignored()** (5 connections) — `server/tests/unit/services/test_room_item_seeder.py`
- **test_template_rooms_are_skipped()** (5 connections) — `server/tests/unit/services/test_room_item_seeder.py`
- **_item_entries()** (4 connections) — `server/services/room_item_seeder.py`
- **.__init__()** (3 connections) — `server/game/items/item_factory.py`
- **Room** (3 connections)
- **_as_entry()** (2 connections) — `server/services/room_item_seeder.py`
- **.add_room_drop()** (2 connections) — `server/services/room_item_seeder.py`
- **.list_rooms()** (2 connections) — `server/services/room_item_seeder.py`
- *... and 24 more nodes in this community*

## Relationships

- [item_factory.py](item_factory.py.md) (13 shared connections)
- [DatabaseError](DatabaseError.md) (6 shared connections)
- [resolve_weapon_attack_from_equipped](resolve_weapon_attack_from_equipped.md) (5 shared connections)
- [initialize_components](initialize_components.md) (4 shared connections)
- [lifespan.py](lifespan.py.md) (4 shared connections)
- [Room](Room.md) (4 shared connections)
- [instance_manager.py](instance_manager.py.md) (3 shared connections)
- [ItemPrototypeModel](ItemPrototypeModel.md) (3 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)
- [event_types.py](event_types.py.md) (2 shared connections)
- [room_furniture_loader.py](room_furniture_loader.py.md) (1 shared connections)
- [items/catalog_dml.py](items-catalog_dml.py.md) (1 shared connections)

## Source Files

- `server/game/items/item_factory.py`
- `server/services/room_item_seeder.py`
- `server/tests/unit/services/test_room_item_seeder.py`

## Audit Trail

- EXTRACTED: 125 (86%)
- INFERRED: 21 (14%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*