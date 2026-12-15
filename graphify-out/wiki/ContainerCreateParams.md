# ContainerCreateParams

> 64 nodes

## Key Concepts

- **test_bank_service.py** (29 connections) — `server/tests/unit/services/test_bank_service.py`
- **bank_service.py** (22 connections) — `server/services/bank_service.py`
- **get_or_create_bank_box()** (21 connections) — `server/services/bank_service.py`
- **test_bank_box_persistence.py** (20 connections) — `server/tests/integration/test_bank_box_persistence.py`
- **container_create_params.py** (19 connections) — `server/persistence/container_create_params.py`
- **forward_to_bank_box()** (16 connections) — `server/services/bank_service.py`
- **FakeBankPersistence** (14 connections) — `server/tests/unit/services/test_bank_service.py`
- **test_box_is_created_once_and_stacks_persist_in_order_without_trimming()** (12 connections) — `server/tests/integration/test_bank_box_persistence.py`
- **test_deleting_the_owner_leaves_an_orphaned_box_nobody_can_look_up()** (12 connections) — `server/tests/integration/test_bank_box_persistence.py`
- **BankBoxPersistence** (11 connections) — `server/services/bank_service.py`
- **test_each_owner_has_their_own_box_and_the_database_allows_only_one_each()** (10 connections) — `server/tests/integration/test_bank_box_persistence.py`
- **test_forward_waits_for_a_unit_holding_the_box_then_appends_to_what_it_wrote()** (9 connections) — `server/tests/unit/services/test_bank_service.py`
- **asyncio** (9 connections)
- **_create_player()** (8 connections) — `server/tests/integration/test_bank_box_persistence.py`
- **test_forward_over_fills_a_full_box_rather_than_evicting()** (8 connections) — `server/tests/unit/services/test_bank_service.py`
- **is_bank_room()** (7 connections) — `server/services/bank_service.py`
- **_cleanup()** (7 connections) — `server/tests/integration/test_bank_box_persistence.py`
- **test_forward_creates_the_box_when_the_player_has_none()** (7 connections) — `server/tests/unit/services/test_bank_service.py`
- **_registry()** (6 connections) — `server/tests/unit/services/test_bank_service.py`
- **test_a_create_failure_with_no_box_to_fall_back_on_is_raised()** (6 connections) — `server/tests/unit/services/test_bank_service.py`
- **box_writes()** (5 connections) — `server/tests/unit/services/test_bank_service.py`
- **test_losing_a_create_race_uses_the_winners_box()** (5 connections) — `server/tests/unit/services/test_bank_service.py`
- **async_sessionmaker** (5 connections)
- **AsyncSession** (5 connections)
- **_box()** (4 connections) — `server/tests/unit/services/test_bank_service.py`
- *... and 39 more nodes in this community*

## Relationships

- [DatabaseError](DatabaseError.md) (10 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (7 shared connections)
- [bank_commands.py](bank_commands.py.md) (6 shared connections)
- [test_container_persistence_async_helpers.py](test_container_persistence_async_helpers.py.md) (5 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (4 shared connections)
- [InstanceFlushService](InstanceFlushService.md) (4 shared connections)
- [test_registry_container_transfer.py](test_registry_container_transfer.py.md) (4 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (4 shared connections)
- [server/models/__init__.py](server-models-__init__.py.md) (3 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (3 shared connections)
- [FakeDatabase](FakeDatabase.md) (2 shared connections)
- [ContainerData](ContainerData.md) (2 shared connections)

## Source Files

- `server/persistence/container_create_params.py`
- `server/services/bank_service.py`
- `server/tests/integration/test_bank_box_persistence.py`
- `server/tests/unit/services/test_bank_service.py`

## Audit Trail

- EXTRACTED: 205 (97%)
- INFERRED: 7 (3%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*