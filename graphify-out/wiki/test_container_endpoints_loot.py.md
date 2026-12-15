# test_container_endpoints_loot.py

> 25 nodes

## Key Concepts

- **test_container_endpoints_loot.py** (23 connections) — `server/tests/unit/api/test_container_endpoints_loot.py`
- **test_a_failed_loot_maps_to_its_status()** (12 connections) — `server/tests/unit/api/test_container_endpoints_loot.py`
- **test_loot_all_hands_the_whole_loot_to_the_service()** (11 connections) — `server/tests/unit/api/test_container_endpoints_loot.py`
- **test_an_unauthenticated_loot_is_refused()** (9 connections) — `server/tests/unit/api/test_container_endpoints_loot.py`
- **_install()** (8 connections) — `server/tests/unit/api/test_container_endpoints_loot.py`
- **test_the_route_is_post_loot_all_and_passes_the_apps_registry()** (8 connections) — `server/tests/unit/api/test_container_endpoints_loot.py`
- **_Service** (7 connections) — `server/tests/unit/api/test_container_endpoints_loot.py`
- **register_loot_endpoints()** (6 connections) — `server/api/container_endpoints_loot.py`
- **_request()** (6 connections) — `server/tests/unit/api/test_container_endpoints_loot.py`
- **MonkeyPatch** (5 connections)
- **.emit()** (4 connections) — `server/game/player_registry/aggregate.py`
- **.loot_all()** (4 connections) — `server/tests/unit/api/test_container_endpoints_loot.py`
- **_empty_container()** (3 connections) — `server/tests/unit/api/test_container_endpoints_loot.py`
- **FastAPI** (3 connections)
- **BaseEvent** (2 connections)
- **UUID** (2 connections)
- **APIRouter** (1 connections)
- **ContainerComponent** (1 connections)
- **Exception** (1 connections)
- **parametrize** (1 connections)
- **Register loot-all endpoint to the router.** (1 connections) — `server/api/container_endpoints_loot.py`
- **Queue a domain event; it is published only if the unit of work commits.** (1 connections) — `server/game/player_registry/aggregate.py`
- **Unit tests for the loot-all endpoint. The endpoint hands the whole loot to…** (1 connections) — `server/tests/unit/api/test_container_endpoints_loot.py`
- **ContainerService's loot_all, recording what it was asked.** (1 connections) — `server/tests/unit/api/test_container_endpoints_loot.py`
- **Route the endpoint's lookups to ``service``; returns what it emits, in order.** (1 connections) — `server/tests/unit/api/test_container_endpoints_loot.py`

## Relationships

- [LoggedHTTPException](LoggedHTTPException.md) (7 shared connections)
- [container_endpoints_basic.py](container_endpoints_basic.py.md) (6 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (6 shared connections)
- [FakeDatabase](FakeDatabase.md) (5 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (3 shared connections)
- [ContainerTransferFromMixin](ContainerTransferFromMixin.md) (2 shared connections)
- [server/dependencies.py](server-dependencies.py.md) (1 shared connections)
- [test_container_events.py](test_container_events.py.md) (1 shared connections)
- [DatabaseError](DatabaseError.md) (1 shared connections)
- [ContainerComponent](ContainerComponent.md) (1 shared connections)
- [ContainerServiceError](ContainerServiceError.md) (1 shared connections)

## Source Files

- `server/api/container_endpoints_loot.py`
- `server/game/player_registry/aggregate.py`
- `server/tests/unit/api/test_container_endpoints_loot.py`

## Audit Trail

- EXTRACTED: 74 (95%)
- INFERRED: 4 (5%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*