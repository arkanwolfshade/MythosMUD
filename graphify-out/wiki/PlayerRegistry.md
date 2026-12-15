# PlayerRegistry

> 124 nodes

## Key Concepts

- **PlayerRegistry** (309 connections) — `server/game/player_registry/registry.py`
- **PlayerView** (32 connections) — `server/game/player_registry/aggregate.py`
- **UUID** (22 connections)
- **test_npc_combat_registry_wiring.py** (15 connections) — `server/tests/unit/container/test_npc_combat_registry_wiring.py`
- **LockOrderError** (12 connections) — `server/game/player_registry/registry.py`
- **Lock** (11 connections)
- **async_persistence_access.py** (11 connections) — `server/container/async_persistence_access.py`
- **test_registry_name_lookup.py** (11 connections) — `server/tests/integration/test_registry_name_lookup.py`
- **test_container_player_registry_access.py** (11 connections) — `server/tests/unit/container/test_container_player_registry_access.py`
- **.get()** (10 connections) — `server/game/player_registry/registry.py`
- **._lock_and_load()** (10 connections) — `server/game/player_registry/registry.py`
- **._open_unit()** (9 connections) — `server/game/player_registry/registry.py`
- **test_a_deleted_character_is_not_found_and_its_name_can_be_reused()** (9 connections) — `server/tests/integration/test_registry_name_lookup.py`
- **test_a_name_finds_the_active_character_whatever_its_case()** (9 connections) — `server/tests/integration/test_registry_name_lookup.py`
- **_create_npc_services_on_app()** (8 connections) — `server/app/lifespan_startup.py`
- **get_container_player_registry()** (8 connections) — `server/container/async_persistence_access.py`
- **._flush_one()** (8 connections) — `server/game/player_registry/registry.py`
- **._load_if_needed()** (8 connections) — `server/game/player_registry/registry.py`
- **.mutate_many()** (8 connections) — `server/game/player_registry/registry.py`
- **_Unit** (7 connections) — `server/game/player_registry/registry.py`
- **_held_unit()** (7 connections) — `server/game/player_registry/registry.py`
- **.deleting()** (7 connections) — `server/game/player_registry/registry.py`
- **._lock()** (7 connections) — `server/game/player_registry/registry.py`
- **_create_player()** (7 connections) — `server/tests/integration/test_registry_name_lookup.py`
- **_container_with()** (7 connections) — `server/tests/unit/container/test_container_player_registry_access.py`
- *... and 99 more nodes in this community*

## Relationships

- [PlayerAggregate](PlayerAggregate.md) (34 shared connections)
- [FakeDatabase](FakeDatabase.md) (24 shared connections)
- [MovementService](MovementService.md) (21 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (14 shared connections)
- [test_container_transfers.py](test_container_transfers.py.md) (9 shared connections)
- [container_endpoints_basic.py](container_endpoints_basic.py.md) (8 shared connections)
- [test_first_exposure.py](test_first_exposure.py.md) (8 shared connections)
- [player_service.py](player_service.py.md) (8 shared connections)
- [RegistryPlayerReader](RegistryPlayerReader.md) (7 shared connections)
- [player_snapshot.py](player_snapshot.py.md) (7 shared connections)
- [ContainerCreateParams](ContainerCreateParams.md) (7 shared connections)
- [test_scripted_actions.py](test_scripted_actions.py.md) (7 shared connections)

## Source Files

- `server/app/lifespan_startup.py`
- `server/container/async_persistence_access.py`
- `server/game/player_registry/aggregate.py`
- `server/game/player_registry/registry.py`
- `server/services/player_health_service.py`
- `server/tests/integration/test_registry_name_lookup.py`
- `server/tests/unit/container/test_container_player_registry_access.py`
- `server/tests/unit/container/test_npc_combat_registry_wiring.py`
- `server/tests/unit/game/test_quest_service.py`
- `server/tests/unit/infrastructure/test_dependencies.py`

## Audit Trail

- EXTRACTED: 573 (96%)
- INFERRED: 25 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*