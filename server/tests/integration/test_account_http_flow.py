"""
The account lifecycle over HTTP, through the real app, auth dependencies and mythos_unit.

Only the live-game container (connection manager, persistence) is faked.
"""

import json
import uuid
from collections.abc import AsyncGenerator, Mapping
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from types import SimpleNamespace
from typing import cast

import pytest
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from starlette.types import ASGIApp, Message, Scope

from server.app.factory import create_app
from server.auth.token_epoch import set_auth_epoch
from server.dependencies import get_container
from server.utils.rate_limiter import auth_login_limiter

pytestmark = pytest.mark.integration


async def _no_characters(_user_id: str) -> list[object]:
    return []


@dataclass
class _Response:
    status_code: int
    text: str

    def json(self) -> object:
        return cast(object, json.loads(self.text))


@dataclass
class _Client:
    """Just enough of an HTTP client to drive the app over ASGI (the project has no HTTP client library)."""

    app: ASGIApp

    async def request(
        self, method: str, path: str, *, headers: Mapping[str, str] | None = None, body: object = None
    ) -> _Response:
        payload = b"" if body is None else json.dumps(body).encode()
        all_headers = {"host": "localhost", "content-type": "application/json", **(headers or {})}
        scope: Scope = {
            "type": "http",
            "asgi": {"version": "3.0"},
            "http_version": "1.1",
            "method": method,
            "scheme": "http",
            "path": path,
            "raw_path": path.encode(),
            "query_string": b"",
            "root_path": "",
            "headers": [(name.lower().encode(), value.encode()) for name, value in all_headers.items()],
            "client": ("127.0.0.1", 1234),
            "server": ("localhost", 80),
        }
        sent: list[Message] = []

        async def receive() -> Message:
            return {"type": "http.request", "body": payload, "more_body": False}

        async def send(message: Message) -> None:
            sent.append(message)

        await self.app(scope, receive, send)
        status = next(cast(int, m["status"]) for m in sent if m["type"] == "http.response.start")
        content = b"".join(cast(bytes, m.get("body", b"")) for m in sent if m["type"] == "http.response.body")
        return _Response(status, content.decode())

    async def get(self, path: str, *, headers: Mapping[str, str] | None = None) -> _Response:
        return await self.request("GET", path, headers=headers)

    async def post(self, path: str, *, json: object, headers: Mapping[str, str] | None = None) -> _Response:
        return await self.request("POST", path, headers=headers, body=json)

    async def patch(self, path: str, *, json: object, headers: Mapping[str, str] | None = None) -> _Response:
        return await self.request("PATCH", path, headers=headers, body=json)


@pytest.fixture
async def client(fresh_database_manager: None, monkeypatch: pytest.MonkeyPatch) -> AsyncGenerator[_Client, None]:
    """The real application, with the rate limit raised so one test can walk the whole flow."""
    _ = fresh_database_manager
    monkeypatch.setattr(auth_login_limiter, "max_requests", 1000)
    app = create_app()
    set_auth_epoch(uuid.uuid4().hex)  # normally done by the app's lifespan
    container = SimpleNamespace(
        connection_manager=SimpleNamespace(player_websockets={}, intentional_disconnects=set[uuid.UUID]()),
        async_persistence=SimpleNamespace(get_active_players_by_user_id=_no_characters),
    )
    app.dependency_overrides[get_container] = lambda: container
    yield _Client(app)


@pytest.fixture
async def invite_code(session_factory: async_sessionmaker[AsyncSession]) -> str:
    code = f"test-{uuid.uuid4().hex[:12]}"
    async with session_factory() as session:
        _ = await session.execute(
            text(
                "INSERT INTO invites (id, invite_code, is_active, expires_at, created_at) "
                + "VALUES (:id, :code, true, :expires, now())"
            ),
            {"id": uuid.uuid4(), "code": code, "expires": datetime.now(UTC).replace(tzinfo=None) + timedelta(days=1)},
        )
        await session.commit()
    return code


def _json(response: _Response) -> dict[str, object]:
    assert response.status_code == 200, response.text
    return cast(dict[str, object], response.json())


def _bearer(body: dict[str, object]) -> dict[str, str]:
    return {"Authorization": f"Bearer {cast(str, body['access_token'])}"}


@pytest.mark.asyncio
async def test_register_change_password_recover_and_delete(client: _Client, invite_code: str) -> None:
    username = f"http{uuid.uuid4().hex[:8]}"
    registered = _json(
        await client.post(
            "/v1/auth/register",
            json={"username": username, "password": "first-password", "invite_code": invite_code},
        )
    )
    codes = cast(list[str], registered["recovery_codes"])
    assert len(codes) == 10
    token = _bearer(registered)

    # The stored placeholder address survives UserRead serialization.
    assert cast(str, _json(await client.get("/v1/users/me", headers=token))["email"]).endswith("@users.example.org")
    patched = await client.patch("/v1/users/me", headers=token, json={"password": "sneaky-password"})
    assert patched.status_code == 422

    viewed = _json(await client.post("/v1/auth/recovery-codes", headers=token, json={"password": "first-password"}))
    assert sorted(cast(list[str], viewed["recovery_codes"])) == sorted(codes)

    _ = _json(
        await client.post(
            "/v1/auth/password",
            headers=token,
            json={"current_password": "first-password", "new_password": "second-password"},
        )
    )
    assert (await client.get("/v1/users/me", headers=token)).status_code == 401

    _ = _json(
        await client.post(
            "/v1/auth/recover",
            json={"username": username, "recovery_code": codes[0], "new_password": "third-password"},
        )
    )
    credentials = {"username": username, "password": "third-password"}
    logged_in = _json(await client.post("/v1/auth/login", json=credentials))
    assert "recovery code" in cast(str, logged_in["security_notice"])
    assert _json(await client.post("/v1/auth/login", json=credentials))["security_notice"] is None

    token = _bearer(logged_in)
    _ = _json(
        await client.post(
            "/v1/auth/account/delete",
            headers=token,
            json={"password": "third-password", "confirm_username": username},
        )
    )
    assert (await client.post("/v1/auth/login", json=credentials)).status_code == 401


def _error_message(response: _Response, status_code: int) -> str:
    assert response.status_code == status_code, response.text
    return cast(str, cast(dict[str, dict[str, object]], response.json())["error"]["message"])


@pytest.mark.asyncio
async def test_refusals_say_why_instead_of_a_generic_message(client: _Client, invite_code: str) -> None:
    username = f"why{uuid.uuid4().hex[:8]}"
    registered = _json(
        await client.post(
            "/v1/auth/register",
            json={"username": username, "password": "first-password", "invite_code": invite_code},
        )
    )
    token = _bearer(registered)

    wrong_password = await client.post("/v1/auth/recovery-codes", headers=token, json={"password": "not-it-at-all"})
    wrong_username = await client.post(
        "/v1/auth/account/delete", headers=token, json={"password": "first-password", "confirm_username": "someone"}
    )
    wrong_code = await client.post(
        "/v1/auth/recover",
        json={"username": username, "recovery_code": "0000-0000-0000", "new_password": "third-password"},
    )

    assert _error_message(wrong_password, 403) == "Incorrect password"
    assert _error_message(wrong_username, 400) == "Username does not match"
    assert _error_message(wrong_code, 401) == "Invalid username or recovery code"
