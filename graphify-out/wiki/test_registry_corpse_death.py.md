# test_registry_corpse_death.py

> 17 nodes

## Key Concepts

- **test_registry_corpse_death.py** (20 connections) — `server/tests/integration/test_registry_corpse_death.py`
- **test_a_failure_late_in_the_death_rolls_back_the_corpse_and_keeps_the_player_dressed()** (15 connections) — `server/tests/integration/test_registry_corpse_death.py`
- **test_death_moves_carried_and_worn_gear_onto_a_corpse_in_one_transaction()** (13 connections) — `server/tests/integration/test_registry_corpse_death.py`
- **_dress()** (8 connections) — `server/tests/integration/test_registry_corpse_death.py`
- **_create_player()** (7 connections) — `server/tests/integration/test_registry_corpse_death.py`
- **_cleanup()** (6 connections) — `server/tests/integration/test_registry_corpse_death.py`
- **_saved_inventory()** (6 connections) — `server/tests/integration/test_registry_corpse_death.py`
- **UUID** (6 connections)
- **_corpses()** (5 connections) — `server/tests/integration/test_registry_corpse_death.py`
- **async_sessionmaker** (5 connections)
- **AsyncSession** (5 connections)
- **_stack()** (2 connections) — `server/tests/integration/test_registry_corpse_death.py`
- **asyncio** (2 connections)
- **usefixtures** (2 connections)
- **MonkeyPatch** (1 connections)
- **Integration test: a death's corpse transfer is one player-registry transaction…** (1 connections) — `server/tests/integration/test_registry_corpse_death.py`
- **Carry a keepsake, wear a backpack holding a coin (its own equipment-container…** (1 connections) — `server/tests/integration/test_registry_corpse_death.py`

## Relationships

- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (5 shared connections)
- [test_corpse_lifecycle_decay.py](test_corpse_lifecycle_decay.py.md) (5 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (4 shared connections)
- [server/models/__init__.py](server-models-__init__.py.md) (3 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [models/user.py](models-user.py.md) (1 shared connections)
- [ContainerCreateParams](ContainerCreateParams.md) (1 shared connections)
- [corpse_lifecycle_service.py](corpse_lifecycle_service.py.md) (1 shared connections)

## Source Files

- `server/tests/integration/test_registry_corpse_death.py`

## Audit Trail

- EXTRACTED: 58 (92%)
- INFERRED: 5 (8%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*