# container_endpoints_basic.py

> 212 nodes

## Key Concepts

- **container_endpoints_basic.py** (55 connections) — `server/api/container_endpoints_basic.py`
- **test_container_helpers.py** (40 connections) — `server/tests/unit/api/test_container_helpers.py`
- **api/container_helpers.py** (37 connections) — `server/api/container_helpers.py`
- **transfer_items()** (33 connections) — `server/api/container_endpoints_basic.py`
- **test_containers.py** (27 connections) — `server/tests/unit/api/test_containers.py`
- **open_container()** (26 connections) — `server/api/container_endpoints_basic.py`
- **get_container_service()** (26 connections) — `server/api/container_helpers.py`
- **container_endpoints_loot.py** (26 connections) — `server/api/container_endpoints_loot.py`
- **close_container()** (22 connections) — `server/api/container_endpoints_basic.py`
- **handle_container_service_error()** (20 connections) — `server/api/container_helpers.py`
- **get_player_id_from_user()** (19 connections) — `server/api/container_helpers.py`
- **loot_all_items()** (18 connections) — `server/api/container_endpoints_loot.py`
- **test_container_endpoints_basic_weapon.py** (15 connections) — `server/tests/unit/api/test_container_endpoints_basic_weapon.py`
- **_convert_container_dict_to_container_data()** (12 connections) — `server/api/container_endpoints_basic.py`
- **execute_transfer()** (11 connections) — `server/api/container_helpers.py`
- **apply_rate_limiting_for_close_container()** (10 connections) — `server/api/container_helpers.py`
- **apply_rate_limiting_for_loot_all()** (10 connections) — `server/api/container_helpers.py`
- **apply_rate_limiting_for_open_container()** (10 connections) — `server/api/container_helpers.py`
- **apply_rate_limiting_for_transfer()** (10 connections) — `server/api/container_helpers.py`
- **validate_user_for_close_container()** (10 connections) — `server/api/container_helpers.py`
- **validate_user_for_loot_all()** (10 connections) — `server/api/container_helpers.py`
- **validate_user_for_open_container()** (10 connections) — `server/api/container_helpers.py`
- **validate_user_for_transfer()** (10 connections) — `server/api/container_helpers.py`
- **test_transfer_items_pushes_the_committed_inventory_before_the_container_update()** (10 connections) — `server/tests/unit/api/test_containers.py`
- **Request** (10 connections)
- *... and 187 more nodes in this community*

## Relationships

- [LoggedHTTPException](LoggedHTTPException.md) (36 shared connections)
- [asyncio](asyncio.md) (27 shared connections)
- [ContainerServiceError](ContainerServiceError.md) (17 shared connections)
- [DatabaseError](DatabaseError.md) (16 shared connections)
- [ContainerService](ContainerService.md) (14 shared connections)
- [test_container_events.py](test_container_events.py.md) (14 shared connections)
- [models/user.py](models-user.py.md) (10 shared connections)
- [handle_transfer_items_exceptions](handle_transfer_items_exceptions.md) (10 shared connections)
- [server/dependencies.py](server-dependencies.py.md) (9 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (8 shared connections)
- [test_player_disconnect_handlers.py](test_player_disconnect_handlers.py.md) (7 shared connections)
- [AsyncPersistenceLayer](AsyncPersistenceLayer.md) (6 shared connections)

## Source Files

- `server/api/container_endpoints_basic.py`
- `server/api/container_endpoints_loot.py`
- `server/api/container_helpers.py`
- `server/schemas/containers/__init__.py`
- `server/schemas/containers/container.py`
- `server/schemas/containers/container_data.py`
- `server/services/container_service.py`
- `server/tests/unit/api/test_container_endpoints_basic_weapon.py`
- `server/tests/unit/api/test_container_helpers.py`
- `server/tests/unit/api/test_container_helpers_loot.py`
- `server/tests/unit/api/test_containers.py`

## Audit Trail

- EXTRACTED: 565 (96%)
- INFERRED: 26 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*