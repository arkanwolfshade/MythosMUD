# handle_transfer_items_exceptions

> 143 nodes

## Key Concepts

- **handle_transfer_items_exceptions()** (27 connections) — `server/api/container_exception_handlers.py`
- **test_container_exception_handlers.py** (27 connections) — `server/tests/unit/api/test_container_exception_handlers.py`
- **handle_open_container_exceptions()** (22 connections) — `server/api/container_exception_handlers.py`
- **container_exception_handlers.py** (22 connections) — `server/api/container_exception_handlers.py`
- **handle_close_container_exceptions()** (19 connections) — `server/api/container_exception_handlers.py`
- **handle_loot_all_exceptions()** (18 connections) — `server/api/container_exception_handlers.py`
- **create_error_context()** (17 connections) — `server/api/container_helpers.py`
- **TestHandleTransferItemsExceptions** (12 connections) — `server/tests/unit/api/test_container_exception_handlers.py`
- **TestHandleOpenContainerExceptions** (10 connections) — `server/tests/unit/api/test_container_exception_handlers.py`
- **_raise_container_http()** (10 connections) — `server/api/container_exception_handlers.py`
- **TestHandleLootAllExceptions** (9 connections) — `server/tests/unit/api/test_container_exception_handlers.py`
- **TestExceptionChaining** (7 connections) — `server/tests/unit/api/test_container_exception_handlers.py`
- **TestExceptionHandlerContext** (7 connections) — `server/tests/unit/api/test_container_exception_handlers.py`
- **TestExceptionHandlerLoggerCalls** (7 connections) — `server/tests/unit/api/test_container_exception_handlers.py`
- **TestHandleCloseContainerExceptions** (7 connections) — `server/tests/unit/api/test_container_exception_handlers.py`
- **TestHandleTransferItemsExceptionsEdgeCases** (7 connections) — `server/tests/unit/api/test_container_exception_handlers.py`
- **_raise_unexpected_container_error()** (7 connections) — `server/api/container_exception_handlers.py`
- **Exception** (7 connections)
- **_raise_for_transfer_service_error()** (6 connections) — `server/api/container_exception_handlers.py`
- **TestHandleCloseContainerExceptionsEdgeCases** (5 connections) — `server/tests/unit/api/test_container_exception_handlers.py`
- **TestHandleOpenContainerExceptionsEdgeCases** (5 connections) — `server/tests/unit/api/test_container_exception_handlers.py`
- **TestCreateErrorContext** (5 connections) — `server/tests/unit/api/test_container_helpers.py`
- **.test_handle_open_container_exceptions_open_by_another_player()** (5 connections) — `server/tests/unit/api/test_container_exception_handlers.py`
- **UUID** (5 connections)
- **Test handle_transfer_items_exceptions detects mutation token error.** (5 connections) — `server/tests/unit/api/test_container_exception_handlers.py`
- *... and 118 more nodes in this community*

## Relationships

- [ContainerServiceError](ContainerServiceError.md) (39 shared connections)
- [LoggedHTTPException](LoggedHTTPException.md) (15 shared connections)
- [container_endpoints_basic.py](container_endpoints_basic.py.md) (10 shared connections)
- [User](User.md) (7 shared connections)
- [ValueError](ValueError.md) (5 shared connections)
- [_Request](_Request.md) (4 shared connections)
- [ValidationError](ValidationError.md) (3 shared connections)
- [PydanticErrorHandler](PydanticErrorHandler.md) (2 shared connections)
- [enhanced_logging_config.py](enhanced_logging_config.py.md) (2 shared connections)
- [DatabaseError](DatabaseError.md) (2 shared connections)
- [models/user.py](models-user.py.md) (2 shared connections)
- [asyncio](asyncio.md) (1 shared connections)

## Source Files

- `server/api/container_exception_handlers.py`
- `server/api/container_helpers.py`
- `server/tests/unit/api/test_container_exception_handlers.py`
- `server/tests/unit/api/test_container_helpers.py`

## Audit Trail

- EXTRACTED: 264 (83%)
- INFERRED: 55 (17%)
- AMBIGUOUS: 0 (0%)

---

*Part of the graphify knowledge wiki. See [index](index.md) to navigate.*