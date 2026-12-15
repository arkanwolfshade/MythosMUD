# server/persistence/__init__.py

> 32 nodes

## Key Concepts

- **item_instance_persistence.py** (21 connections) — `server/persistence/item_instance_persistence.py`
- **test_item_instance_persistence.py** (16 connections) — `server/tests/unit/persistence/test_item_instance_persistence.py`
- **create_item_instance()** (11 connections) — `server/persistence/item_instance_persistence.py`
- **ensure_item_instance()** (11 connections) — `server/persistence/item_instance_persistence.py`
- **CreateItemInstanceInput** (10 connections) — `server/async_persistence_constants.py`
- **EnsureItemInstanceInput** (8 connections) — `server/async_persistence_constants.py`
- **async_persistence_constants.py** (8 connections) — `server/async_persistence_constants.py`
- **Any** (7 connections)
- **_execute_item_instance_upsert()** (6 connections) — `server/persistence/item_instance_persistence.py`
- **get_item_instance()** (6 connections) — `server/persistence/item_instance_persistence.py`
- **item_instance_exists()** (6 connections) — `server/persistence/item_instance_persistence.py`
- **_handle_item_instance_db_error()** (5 connections) — `server/persistence/item_instance_persistence.py`
- **_item_instance_row_values()** (4 connections) — `server/persistence/item_instance_persistence.py`
- **test_create_item_instance_db_error()** (3 connections) — `server/tests/unit/persistence/test_item_instance_persistence.py`
- **test_create_item_instance_missing_id()** (3 connections) — `server/tests/unit/persistence/test_item_instance_persistence.py`
- **test_create_item_instance_success()** (2 connections) — `server/tests/unit/persistence/test_item_instance_persistence.py`
- **test_ensure_item_instance_calls_create()** (2 connections) — `server/tests/unit/persistence/test_item_instance_persistence.py`
- **test_get_item_instance_found()** (2 connections) — `server/tests/unit/persistence/test_item_instance_persistence.py`
- **test_get_item_instance_not_found()** (2 connections) — `server/tests/unit/persistence/test_item_instance_persistence.py`
- **test_item_instance_exists_false()** (2 connections) — `server/tests/unit/persistence/test_item_instance_persistence.py`
- **test_item_instance_exists_true()** (2 connections) — `server/tests/unit/persistence/test_item_instance_persistence.py`
- **TypedDict** (2 connections)
- **Exception** (1 connections)
- **Constants and shared types for async persistence layer. Extracted to keep…** (1 connections) — `server/async_persistence_constants.py`
- **Optional fields for create_item_instance. owner_type, owner_id, etc. with…** (1 connections) — `server/async_persistence_constants.py`
- *... and 7 more nodes in this community*

## Relationships

- [item_instance_persistence_async.py](item_instance_persistence_async.py.md) (8 shared connections)
- [test_container_persistence_extended_row_helpers.py](test_container_persistence_extended_row_helpers.py.md) (5 shared connections)
- [log_and_raise](log_and_raise.md) (4 shared connections)
- [DatabaseError](DatabaseError.md) (4 shared connections)
- [ValidationError](ValidationError.md) (3 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)
- [ApplicationContainer](ApplicationContainer.md) (1 shared connections)
- [AsyncPersistenceContainerFacade](AsyncPersistenceContainerFacade.md) (1 shared connections)
- [ContainerData](ContainerData.md) (1 shared connections)

## Source Files

- `server/async_persistence_constants.py`
- `server/persistence/item_instance_persistence.py`
- `server/tests/unit/persistence/test_item_instance_persistence.py`

## Audit Trail

- EXTRACTED: 85 (96%)
- INFERRED: 4 (4%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*