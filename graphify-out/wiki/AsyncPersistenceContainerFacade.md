# AsyncPersistenceContainerFacade

> 42 nodes

## Key Concepts

- **AsyncPersistenceContainerFacade** (16 connections) — `server/async_persistence_container_facade.py`
- **async_persistence_types.py** (16 connections) — `server/async_persistence_types.py`
- **async_persistence_container_facade.py** (10 connections) — `server/async_persistence_container_facade.py`
- **ContainerCreateKwargs** (6 connections) — `server/async_persistence_types.py`
- **CorruptionAdjustOptions** (6 connections) — `server/async_persistence_types.py`
- **.ensure_item_instance()** (6 connections) — `server/async_persistence_container_facade.py`
- **UUID** (6 connections)
- **.create_container()** (5 connections) — `server/async_persistence_container_facade.py`
- **.add()** (4 connections) — `server/async_persistence_types.py`
- **.create_item_instance()** (3 connections) — `server/async_persistence_container_facade.py`
- **.get_bank_container()** (3 connections) — `server/async_persistence_container_facade.py`
- **.get_container()** (3 connections) — `server/async_persistence_container_facade.py`
- **.get_containers_by_entity_id()** (3 connections) — `server/async_persistence_container_facade.py`
- **.get_decayed_containers()** (3 connections) — `server/async_persistence_container_facade.py`
- **.remove_by_type()** (3 connections) — `server/async_persistence_types.py`
- **TypedDict** (3 connections)
- **UUID** (3 connections)
- **.delete_container()** (2 connections) — `server/async_persistence_container_facade.py`
- **.get_containers_by_room_id()** (2 connections) — `server/async_persistence_container_facade.py`
- **.item_instance_exists()** (2 connections) — `server/async_persistence_container_facade.py`
- **.update_container()** (2 connections) — `server/async_persistence_container_facade.py`
- **datetime** (2 connections)
- **Unpack** (2 connections)
- **ContainerCreateParams** (1 connections)
- **CreateItemInstanceInput** (1 connections)
- *... and 17 more nodes in this community*

## Relationships

- [ApplicationContainer](ApplicationContainer.md) (4 shared connections)
- [is_player_in_login_grace_period](is_player_in_login_grace_period.md) (4 shared connections)
- [PlayerEffectsWriting](PlayerEffectsWriting.md) (4 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (2 shared connections)
- [UUID](UUID.md) (1 shared connections)
- [object](object.md) (1 shared connections)
- [test_inventory_helpers_extended.py](test_inventory_helpers_extended.py.md) (1 shared connections)
- [server/persistence/__init__.py](server-persistence-__init__.py.md) (1 shared connections)
- [ContainerCreateParams](ContainerCreateParams.md) (1 shared connections)
- [log_and_raise](log_and_raise.md) (1 shared connections)
- [event_types.py](event_types.py.md) (1 shared connections)
- [PlayerEffectsPart](PlayerEffectsPart.md) (1 shared connections)

## Source Files

- `server/async_persistence_container_facade.py`
- `server/async_persistence_types.py`

## Audit Trail

- EXTRACTED: 74 (95%)
- INFERRED: 4 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*