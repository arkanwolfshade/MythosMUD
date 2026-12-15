# corpse_lifecycle_service.py

> 55 nodes

## Key Concepts

- **corpse_lifecycle_service.py** (40 connections) — `server/services/corpse_lifecycle_service.py`
- **ContainerComponent** (15 connections)
- **UUID** (11 connections)
- **._move_gear_onto_corpses()** (10 connections) — `server/services/corpse_lifecycle_service.py`
- **_get_enum_value()** (10 connections) — `server/services/corpse_lifecycle_service.py`
- **.create_corpse_on_death()** (8 connections) — `server/services/corpse_lifecycle_service.py`
- **_corpse_create_write()** (7 connections) — `server/services/corpse_lifecycle_service.py`
- **.cleanup_decayed_corpse()** (7 connections) — `server/services/corpse_lifecycle_service.py`
- **._require_corpse_container()** (7 connections) — `server/services/corpse_lifecycle_service.py`
- **_filter_container_data()** (7 connections) — `server/services/corpse_lifecycle_service.py`
- **.get_decayed_corpses_in_room()** (6 connections) — `server/services/corpse_lifecycle_service.py`
- **._register_corpse_on_room()** (6 connections) — `server/services/corpse_lifecycle_service.py`
- **._worn_container_rows()** (6 connections) — `server/services/corpse_lifecycle_service.py`
- **_death_items()** (6 connections) — `server/services/corpse_lifecycle_service.py`
- **_container_delete_write()** (5 connections) — `server/services/corpse_lifecycle_service.py`
- **.can_access_corpse()** (5 connections) — `server/services/corpse_lifecycle_service.py`
- **.get_all_decayed_corpses()** (5 connections) — `server/services/corpse_lifecycle_service.py`
- **.__init__()** (5 connections) — `server/services/corpse_lifecycle_service.py`
- **_inner_container_of()** (5 connections) — `server/services/corpse_lifecycle_service.py`
- **._build_corpse_component()** (4 connections) — `server/services/corpse_lifecycle_service.py`
- **.cleanup_all_decayed_corpses()** (4 connections) — `server/services/corpse_lifecycle_service.py`
- **.cleanup_decayed_corpses_in_room()** (4 connections) — `server/services/corpse_lifecycle_service.py`
- **._emit_corpse_created()** (4 connections) — `server/services/corpse_lifecycle_service.py`
- **.is_corpse_decayed()** (4 connections) — `server/services/corpse_lifecycle_service.py`
- **._live_room()** (4 connections) — `server/services/corpse_lifecycle_service.py`
- *... and 30 more nodes in this community*

## Relationships

- [test_corpse_lifecycle_decay.py](test_corpse_lifecycle_decay.py.md) (23 shared connections)
- [test_container_persistence_async_helpers.py](test_container_persistence_async_helpers.py.md) (5 shared connections)
- [test_corpse_lifecycle_service.py](test_corpse_lifecycle_service.py.md) (4 shared connections)
- [_RoomContainers](_RoomContainers.md) (4 shared connections)
- [emit_inventory_updated](emit_inventory_updated.md) (3 shared connections)
- [MythosTickScheduler](MythosTickScheduler.md) (3 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (3 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (2 shared connections)
- [DatabaseError](DatabaseError.md) (2 shared connections)
- [InventoryService](InventoryService.md) (2 shared connections)
- [game_tick_status_effects.py](game_tick_status_effects.py.md) (2 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (1 shared connections)

## Source Files

- `server/services/corpse_lifecycle_service.py`
- `server/tests/unit/services/test_corpse_lifecycle_service.py`

## Audit Trail

- EXTRACTED: 150 (100%)
- INFERRED: 0 (0%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*