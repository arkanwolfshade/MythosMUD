"""Client IP addresses must never reach a persistent log."""

import logging
import sys

import pytest
from fastapi import Request, WebSocket
from starlette.types import Message, Receive, Scope, Send

from server.middleware import comprehensive_logging, correlation_middleware
from server.services.admin_auth_service import AdminAction, AdminAuthService, AdminRole
from server.structured_logging.enhanced_logging_config import (
    _configure_enhanced_uvicorn_logging,  # pyright: ignore[reportPrivateUsage]  # Reason: TEST_INTERNALS - no public seam. Appropriate because: the public setup reconfigures the whole logging system for every later test.
)
from server.structured_logging.logging_processors import sanitize_sensitive_data
from server.utils.enhanced_error_logging import create_enhanced_error_context

ADDRESS = "203.0.113.7"


@pytest.mark.parametrize("key", ["client_ip", "remote_addr", "ip_address"])
def test_address_fields_are_redacted_even_when_nested(key: str) -> None:
    event = sanitize_sensitive_data(None, "info", {key: ADDRESS, "context": {key: ADDRESS}})
    assert ADDRESS not in str(event)


def test_uvicorn_does_not_log_client_addresses(monkeypatch: pytest.MonkeyPatch) -> None:
    access = logging.getLogger("uvicorn.access")
    error = logging.getLogger("uvicorn.error")
    for logger in (access, error, logging.getLogger("uvicorn")):
        monkeypatch.setattr(logger, "handlers", list(logger.handlers))
        monkeypatch.setattr(logger, "filters", list(logger.filters))
        monkeypatch.setattr(logger, "disabled", logger.disabled)
        monkeypatch.setattr(logger, "level", logger.level)

    _configure_enhanced_uvicorn_logging()

    def passes(message: str, *args: object) -> bool:
        record = error.makeRecord(error.name, logging.INFO, __file__, 1, message, args, None)
        return bool(error.filter(record))

    assert access.disabled
    assert not passes('%s - "WebSocket %s" [accepted]', f"{ADDRESS}:5000", "/v1/api/ws")
    assert not passes('%s - "WebSocket %s" 403', f"{ADDRESS}:5000", "/v1/api/ws")
    assert passes("Application startup complete.")


class _Logger:
    """Records every log call as text."""

    def __init__(self) -> None:
        self.lines: list[str] = []

    def debug(self, event: str, *args: object, **fields: object) -> None:
        self.lines.append(f"{event} {args} {fields}")

    def info(self, event: str, *args: object, **fields: object) -> None:
        self.debug(event, *args, **fields)

    def warning(self, event: str, *args: object, **fields: object) -> None:
        self.debug(event, *args, **fields)

    def error(self, event: str, *args: object, **fields: object) -> None:
        self.debug(event, *args, **fields)


def _scope() -> Scope:
    return {
        "type": "http",
        "method": "GET",
        "scheme": "http",
        "path": "/v1/thing",
        "query_string": b"",
        "headers": [(b"host", b"localhost")],
        "client": (ADDRESS, 5000),
        "server": ("localhost", 80),
    }


async def _receive() -> Message:
    return {"type": "http.request", "body": b"", "more_body": False}


async def _send(_message: Message) -> None:
    return None


async def _ok_app(_scope_: Scope, _receive_: Receive, send: Send) -> None:
    await send({"type": "http.response.start", "status": 200, "headers": []})
    await send({"type": "http.response.body", "body": b""})


async def _broken_app(_scope_: Scope, _receive_: Receive, _send_: Send) -> None:
    raise RuntimeError("boom")


@pytest.mark.asyncio
async def test_correlation_middleware_does_not_record_the_address(monkeypatch: pytest.MonkeyPatch) -> None:
    logger = _Logger()
    bound: list[str] = []

    def bind(**fields: object) -> None:
        bound.append(str(fields))

    monkeypatch.setattr(correlation_middleware, "logger", logger)
    monkeypatch.setattr(correlation_middleware, "bind_request_context", bind)

    await correlation_middleware.CorrelationMiddleware(_ok_app)(_scope(), _receive, _send)

    assert bound and logger.lines
    assert ADDRESS not in str(bound) + str(logger.lines)


@pytest.mark.asyncio
async def test_request_logging_does_not_record_the_address(monkeypatch: pytest.MonkeyPatch) -> None:
    logger = _Logger()
    monkeypatch.setattr(comprehensive_logging, "logger", logger)

    await comprehensive_logging.ComprehensiveLoggingMiddleware(_ok_app)(_scope(), _receive, _send)
    with pytest.raises(RuntimeError):
        await comprehensive_logging.ComprehensiveLoggingMiddleware(_broken_app)(_scope(), _receive, _send)

    assert any(line.startswith("Unhandled exception in request") for line in logger.lines)
    assert ADDRESS not in str(logger.lines)


def test_error_context_does_not_carry_the_address() -> None:
    websocket = WebSocket({**_scope(), "type": "websocket", "scheme": "ws"}, _receive, _send)

    from_request = create_enhanced_error_context(request=Request(_scope()))
    from_websocket = create_enhanced_error_context(websocket=websocket)

    assert ADDRESS not in str(from_request.metadata) + str(from_websocket.metadata)


def test_admin_actions_are_logged_without_the_address(monkeypatch: pytest.MonkeyPatch) -> None:
    logger = _Logger()
    # `server.services.admin_auth_service` as an attribute is the singleton, which shadows the module.
    monkeypatch.setattr(sys.modules[AdminAuthService.__module__], "logger", logger)
    service = AdminAuthService()
    request = Request(_scope())

    service._update_session("id", "keeper", AdminRole.ADMIN, request)  # pyright: ignore[reportPrivateUsage]  # Reason: TEST_INTERNALS - no public seam. Appropriate because: the public path needs a full auth dependency chain to reach this log call.
    service._log_audit_event(  # pyright: ignore[reportPrivateUsage]  # Reason: TEST_INTERNALS - no public seam. Appropriate because: the public path needs a full auth dependency chain to reach this log call.
        "id", "keeper", next(iter(AdminAction)), "success", request
    )

    assert any(line.startswith("Admin session created") for line in logger.lines)
    assert any(line.startswith("Admin action logged") for line in logger.lines)
    assert ADDRESS not in str(logger.lines)
    # Kept in memory, for the running process only.
    assert service.audit_log[-1]["ip_address"] == ADDRESS
