# PlayerEffectsWriting

> 11 nodes

## Key Concepts

- **PlayerEffectsWriting** (12 connections) — `server/async_persistence_types.py`
- **InstanceRoomLookup** (7 connections) — `server/async_persistence_types.py`
- **.set_effects_service()** (3 connections) — `server/async_persistence.py`
- **.set_instance_manager()** (3 connections) — `server/async_persistence.py`
- **.set_effects_service()** (2 connections) — `server/tests/unit/container/test_combat_registry_wiring.py`
- **Protocol** (2 connections)
- **.get_room_by_id()** (1 connections) — `server/async_persistence_types.py`
- **Set the instance manager for instanced room lookup (instance-first).** (1 connections) — `server/async_persistence.py`
- **Set the PlayerEffects (on the player registry) that adding and removing effects…** (1 connections) — `server/async_persistence.py`
- **Minimal instance-manager surface used for instanced room lookup.** (1 connections) — `server/async_persistence_types.py`
- **Starting and ending a player's status effects, as the persistence layer…** (1 connections) — `server/async_persistence_types.py`

## Relationships

- [AsyncPersistenceContainerFacade](AsyncPersistenceContainerFacade.md) (4 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (4 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (3 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (2 shared connections)
- [UUID](UUID.md) (1 shared connections)

## Source Files

- `server/async_persistence.py`
- `server/async_persistence_types.py`
- `server/tests/unit/container/test_combat_registry_wiring.py`

## Audit Trail

- EXTRACTED: 21 (88%)
- INFERRED: 3 (12%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*