# ContainerTransferFromMixin

> 51 nodes

## Key Concepts

- **ContainerTransferFromMixin** (20 connections) — `server/services/container_service_transfer_from.py`
- **ContainerTransferToMixin** (18 connections) — `server/services/container_service_transfer_to.py`
- **container_items_write()** (14 connections) — `server/services/container_service_transfer_to.py`
- **.transfer_to_container()** (13 connections) — `server/services/container_service_transfer_to.py`
- **.transfer_from_container()** (11 connections) — `server/services/container_service_transfer_from.py`
- **._require_container_component()** (9 connections) — `server/services/container_service_transfer_to.py`
- **UUID** (9 connections)
- **.loot_all()** (8 connections) — `server/services/container_service_transfer_from.py`
- **._add_to_carried()** (7 connections) — `server/services/container_service_transfer_from.py`
- **._loot_into()** (7 connections) — `server/services/container_service_transfer_from.py`
- **._resolve_container_stack()** (7 connections) — `server/services/container_service_transfer_from.py`
- **._audit_transfer()** (7 connections) — `server/services/container_service_transfer_to.py`
- **InventoryStack** (7 connections)
- **LootAllResult** (6 connections) — `server/services/container_service_transfer_from.py`
- **._remove_item_from_container()** (6 connections) — `server/services/container_service_transfer_from.py`
- **._add_stack_to_container_or_raise()** (6 connections) — `server/services/container_service_transfer_to.py`
- **._require_container_has_capacity()** (6 connections) — `server/services/container_service_transfer_to.py`
- **._transfer_unit()** (6 connections) — `server/services/container_service_transfer_to.py`
- **take_carried_stack()** (6 connections) — `server/services/container_service_transfer_to.py`
- **InventoryStack** (6 connections)
- **UUID** (6 connections)
- **._prepare_transfer_item()** (4 connections) — `server/services/container_service_transfer_from.py`
- **._log_container_data_before_validation()** (4 connections) — `server/services/container_service_transfer_to.py`
- **test_resolve_container_stack_expands_client_identifier()** (4 connections) — `server/tests/unit/api/test_container_endpoints_basic_weapon.py`
- **test_resolve_container_stack_keeps_caller_item_when_instance_absent()** (4 connections) — `server/tests/unit/api/test_container_endpoints_basic_weapon.py`
- *... and 26 more nodes in this community*

## Relationships

- [ContainerServiceError](ContainerServiceError.md) (16 shared connections)
- [InventoryService](InventoryService.md) (15 shared connections)
- [PlayerRegistry](PlayerRegistry.md) (4 shared connections)
- [container_endpoints_basic.py](container_endpoints_basic.py.md) (3 shared connections)
- [test_container_endpoints_loot.py](test_container_endpoints_loot.py.md) (2 shared connections)
- [object](object.md) (2 shared connections)
- [test_registry_container_transfer.py](test_registry_container_transfer.py.md) (2 shared connections)
- [ContainerService](ContainerService.md) (1 shared connections)
- [test_container_persistence_async_helpers.py](test_container_persistence_async_helpers.py.md) (1 shared connections)
- [PlayerAggregate](PlayerAggregate.md) (1 shared connections)

## Source Files

- `server/services/container_service_transfer_from.py`
- `server/services/container_service_transfer_to.py`
- `server/tests/unit/api/test_container_endpoints_basic_weapon.py`

## Audit Trail

- EXTRACTED: 123 (88%)
- INFERRED: 17 (12%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*