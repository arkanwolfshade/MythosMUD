# ContainerService

> 79 nodes

## Key Concepts

- **ContainerService** (71 connections) — `server/services/container_service.py`
- **test_container_service.py** (58 connections) — `server/tests/unit/services/test_container_service.py`
- **_container()** (15 connections) — `server/tests/unit/services/test_container_service.py`
- **_container_data()** (14 connections) — `server/tests/unit/services/test_container_service.py`
- **asyncio** (14 connections)
- **_bank_box()** (9 connections) — `server/tests/unit/services/test_container_service.py`
- **_stack()** (6 connections) — `server/tests/unit/services/test_container_service.py`
- **TestExecuteTransfer** (5 connections) — `server/tests/unit/api/test_container_helpers.py`
- **TestGetPlayerIdFromUser** (5 connections) — `server/tests/unit/api/test_container_helpers.py`
- **.test_execute_transfer_to_container()** (5 connections) — `server/tests/unit/api/test_container_helpers.py`
- **.test_execute_transfer_to_player()** (5 connections) — `server/tests/unit/api/test_container_helpers.py`
- **test_open_container_already_open_is_idempotent()** (5 connections) — `server/tests/unit/services/test_container_service.py`
- **test_open_container_player_not_found()** (5 connections) — `server/tests/unit/services/test_container_service.py`
- **test_open_container_rejects_second_player_naming_holder()** (5 connections) — `server/tests/unit/services/test_container_service.py`
- **test_release_player_sessions_frees_containers_for_other_players()** (5 connections) — `server/tests/unit/services/test_container_service.py`
- **test_validate_ownership_orphaned_bank_box_matches_nobody()** (5 connections) — `server/tests/unit/services/test_container_service.py`
- **.test_get_player_id_from_user_not_found()** (4 connections) — `server/tests/unit/api/test_container_helpers.py`
- **.test_get_player_id_from_user_success()** (4 connections) — `server/tests/unit/api/test_container_helpers.py`
- **service()** (4 connections) — `server/tests/unit/services/test_container_service.py`
- **test_close_container_logs_audit_when_data_available()** (4 connections) — `server/tests/unit/services/test_container_service.py`
- **test_lock_container_updates_state()** (4 connections) — `server/tests/unit/services/test_container_service.py`
- **test_open_container_audit_failure_still_succeeds()** (4 connections) — `server/tests/unit/services/test_container_service.py`
- **test_open_container_locked_without_key()** (4 connections) — `server/tests/unit/services/test_container_service.py`
- **test_open_container_sealed_non_admin()** (4 connections) — `server/tests/unit/services/test_container_service.py`
- **test_open_container_success()** (4 connections) — `server/tests/unit/services/test_container_service.py`
- *... and 54 more nodes in this community*

## Relationships

- [container_endpoints_basic.py](container_endpoints_basic.py.md) (14 shared connections)
- [ContainerServiceError](ContainerServiceError.md) (7 shared connections)
- [InventoryService](InventoryService.md) (5 shared connections)
- [ContainerComponent](ContainerComponent.md) (3 shared connections)
- [test_container_bundles.py](test_container_bundles.py.md) (2 shared connections)
- [test_container_transfers.py](test_container_transfers.py.md) (2 shared connections)
- [test_registry_container_transfer.py](test_registry_container_transfer.py.md) (2 shared connections)
- [ValidationError](ValidationError.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [ContainerTransferFromMixin](ContainerTransferFromMixin.md) (1 shared connections)
- [asyncio](asyncio.md) (1 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (1 shared connections)

## Source Files

- `server/services/container_service.py`
- `server/tests/unit/api/test_container_helpers.py`
- `server/tests/unit/services/test_container_service.py`

## Audit Trail

- EXTRACTED: 158 (74%)
- INFERRED: 56 (26%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*