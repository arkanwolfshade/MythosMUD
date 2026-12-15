# InstanceFlushService

> 60 nodes

## Key Concepts

- **InstanceFlushService** (35 connections) — `server/services/instance_flush_service.py`
- **test_instance_flush_service.py** (33 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **FakeBankPersistence** (18 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **_registry()** (15 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **_instance_manager()** (14 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **_stack()** (12 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **asyncio** (12 connections)
- **test_flush_never_evicts_from_a_full_box()** (10 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **test_flush_tears_down_content_first_and_banks_what_its_containers_held()** (10 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **BoxWrites** (10 connections)
- **test_flush_appends_to_an_existing_box()** (9 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **test_flush_destroys_instance_bound_stacks_instead_of_banking_them()** (9 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **test_flush_of_an_unknown_instance_with_leftover_drops_loses_them_without_raising()** (9 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **test_flush_of_an_unknown_instance_skips_content_teardown()** (8 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **test_flush_sends_only_that_instances_drops_to_its_owners_box_then_destroys_it()** (8 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **test_flush_survives_database_errors()** (8 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **test_flush_with_a_malformed_owner_id_loses_the_items_without_raising()** (8 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **test_flush_with_only_instance_bound_stacks_creates_no_box()** (8 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **FakeContent** (7 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **test_flush_all_flushes_every_live_instance_into_each_owners_box()** (7 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **test_flush_with_empty_floor_only_destroys()** (7 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **.__init__()** (6 connections) — `server/services/instance_flush_service.py`
- **RoomDropStore** (5 connections) — `server/services/instance_flush_service.py`
- **box_writes()** (5 connections) — `server/tests/unit/services/test_instance_flush_service.py`
- **.flush()** (4 connections) — `server/services/instance_flush_service.py`
- *... and 35 more nodes in this community*

## Relationships

- [test_player_disconnect_handlers.py](test_player_disconnect_handlers.py.md) (6 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (5 shared connections)
- [ContainerCreateParams](ContainerCreateParams.md) (4 shared connections)
- [DatabaseError](DatabaseError.md) (4 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (3 shared connections)
- [MovementService](MovementService.md) (3 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (3 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (2 shared connections)
- [FakeDatabase](FakeDatabase.md) (2 shared connections)
- [instance_manager.py](instance_manager.py.md) (1 shared connections)
- [ItemPrototypeModel](ItemPrototypeModel.md) (1 shared connections)
- [event_types.py](event_types.py.md) (1 shared connections)

## Source Files

- `server/services/instance_flush_service.py`
- `server/tests/unit/services/test_instance_flush_service.py`

## Audit Trail

- EXTRACTED: 164 (89%)
- INFERRED: 20 (11%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*