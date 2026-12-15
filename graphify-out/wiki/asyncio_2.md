# asyncio

> 53 nodes

## Key Concepts

- **asyncio** (18 connections)
- **TestHelperFunctions** (10 connections) — `server/tests/unit/api/test_containers.py`
- **TestOpenContainer** (10 connections) — `server/tests/unit/api/test_containers.py`
- **TestTransferItems** (10 connections) — `server/tests/unit/api/test_containers.py`
- **TestCloseContainer** (7 connections) — `server/tests/unit/api/test_containers.py`
- **OpenContainerRequest** (7 connections)
- **.test_close_container_rate_limit()** (6 connections) — `server/tests/unit/api/test_containers.py`
- **.test_open_container_access_denied()** (6 connections) — `server/tests/unit/api/test_containers.py`
- **.test_open_container_locked()** (6 connections) — `server/tests/unit/api/test_containers.py`
- **.test_open_container_not_found()** (6 connections) — `server/tests/unit/api/test_containers.py`
- **.test_open_container_rate_limit()** (6 connections) — `server/tests/unit/api/test_containers.py`
- **.test_close_container_not_authenticated()** (5 connections) — `server/tests/unit/api/test_containers.py`
- **.test_close_container_success()** (5 connections) — `server/tests/unit/api/test_containers.py`
- **.test_open_container_not_authenticated()** (5 connections) — `server/tests/unit/api/test_containers.py`
- **.test_open_container_success()** (5 connections) — `server/tests/unit/api/test_containers.py`
- **.test_transfer_items_capacity_error()** (5 connections) — `server/tests/unit/api/test_containers.py`
- **.test_transfer_items_rate_limit()** (5 connections) — `server/tests/unit/api/test_containers.py`
- **.test_transfer_items_stale_token()** (5 connections) — `server/tests/unit/api/test_containers.py`
- **.test_get_player_id_from_user_not_found()** (4 connections) — `server/tests/unit/api/test_containers.py`
- **.test_get_player_id_from_user_success()** (4 connections) — `server/tests/unit/api/test_containers.py`
- **.test_transfer_items_not_authenticated()** (4 connections) — `server/tests/unit/api/test_containers.py`
- **.test_transfer_items_to_container()** (4 connections) — `server/tests/unit/api/test_containers.py`
- **.test_transfer_items_to_player()** (4 connections) — `server/tests/unit/api/test_containers.py`
- **CloseContainerRequest** (4 connections)
- **.test_create_error_context()** (3 connections) — `server/tests/unit/api/test_containers.py`
- *... and 28 more nodes in this community*

## Relationships

- [container_endpoints_basic.py](container_endpoints_basic.py.md) (27 shared connections)
- [DatabaseError](DatabaseError.md) (6 shared connections)
- [ContainerServiceError](ContainerServiceError.md) (5 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (4 shared connections)
- [ContainerService](ContainerService.md) (1 shared connections)
- [handle_transfer_items_exceptions](handle_transfer_items_exceptions.md) (1 shared connections)

## Source Files

- `server/tests/unit/api/test_containers.py`

## Audit Trail

- EXTRACTED: 94 (81%)
- INFERRED: 22 (19%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*