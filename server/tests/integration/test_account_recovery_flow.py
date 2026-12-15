"""
Integration tests for account recovery, password change and account deletion.

Drives the real endpoints and db/procedures/user_accounts.sql against mythos_unit. Only the
connection manager and persistence layer (live-game collaborators) are faked.
"""

import uuid
from collections.abc import AsyncGenerator
from dataclasses import dataclass
from types import SimpleNamespace
from typing import cast

import pytest
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from server.auth import account_endpoints as accounts
from server.auth import account_service
from server.auth.argon2_utils import hash_password, verify_password
from server.auth.session_revocation import token_session_is_current
from server.container import ApplicationContainer
from server.exceptions import LoggedHTTPException
from server.models.user import User

pytestmark = pytest.mark.integration

PASSWORD = "original-password"


class _LiveGame:
    """The connection manager as account_endpoints sees it; records what was disconnected."""

    def __init__(self, player_id: uuid.UUID) -> None:
        self.player_websockets: dict[uuid.UUID, list[str]] = {player_id: ["conn-1"]}
        self.intentional_disconnects: set[uuid.UUID] = set()
        self.dropped: list[uuid.UUID] = []
        self.removed: list[uuid.UUID] = []

    async def disconnect_websocket(self, player_id: uuid.UUID) -> None:
        self.dropped.append(player_id)

    async def force_disconnect_player(self, player_id: uuid.UUID) -> None:
        self.removed.append(player_id)


@dataclass
class _Account:
    user_id: uuid.UUID
    username: str
    player_id: uuid.UUID
    codes: list[str]
    game: _LiveGame
    container: ApplicationContainer


@pytest.fixture
async def account(session_factory: async_sessionmaker[AsyncSession]) -> AsyncGenerator[_Account, None]:
    """One user with a connected character and a full set of recovery codes."""
    user_id, player_id = uuid.uuid4(), uuid.uuid4()
    username = f"rec{uuid.uuid4().hex[:8]}"
    game = _LiveGame(player_id)

    async def characters(_user_id: str) -> list[SimpleNamespace]:
        return [SimpleNamespace(player_id=player_id)]

    persistence = SimpleNamespace(get_active_players_by_user_id=characters)
    container = SimpleNamespace(connection_manager=game, async_persistence=persistence)

    async with session_factory() as session:
        session.add(
            User(
                id=user_id,
                username=username,
                display_name=username,
                email=f"{uuid.uuid4()}@users.example.org",
                hashed_password=hash_password(PASSWORD),
                is_active=True,
                is_superuser=False,
                is_verified=False,
            )
        )
        await session.flush()
        codes = await account_service.issue_recovery_codes(session, user_id)
        await session.commit()

    yield _Account(user_id, username, player_id, codes, game, cast(ApplicationContainer, cast(object, container)))

    async with session_factory() as session:
        _ = await session.execute(text("DELETE FROM users WHERE id = :id"), {"id": user_id})
        await session.commit()


async def _load(session_factory: async_sessionmaker[AsyncSession], user_id: uuid.UUID) -> User:
    async with session_factory() as session:
        user = await session.get(User, user_id)
        assert user is not None
        return user


async def _codes(session_factory: async_sessionmaker[AsyncSession], user_id: uuid.UUID) -> list[str]:
    async with session_factory() as session:
        return await account_service.get_recovery_codes(session, user_id)


async def _recover(
    session_factory: async_sessionmaker[AsyncSession], account: _Account, username: str, code: str
) -> None:
    body = accounts.RecoverRequest(username=username, recovery_code=code, new_password="recovered-password")
    async with session_factory() as session:
        _ = await accounts.recover_account(body, session, account.container)


@pytest.mark.asyncio
async def test_codes_are_stored_encrypted(session_factory: async_sessionmaker[AsyncSession], account: _Account) -> None:
    assert len(account.codes) == 10
    async with session_factory() as session:
        rows = await session.execute(
            text("SELECT ciphertext FROM user_recovery_codes WHERE user_id = :id"), {"id": account.user_id}
        )
        stored = " ".join(cast(list[str], list(rows.scalars())))
    assert all(code not in stored for code in account.codes)


@pytest.mark.asyncio
async def test_recovery_burns_the_code_replaces_it_and_revokes_sessions(
    session_factory: async_sessionmaker[AsyncSession], account: _Account
) -> None:
    used = account.codes[3]

    await _recover(session_factory, account, account.username.upper(), used.lower().replace("-", ""))

    user = await _load(session_factory, account.user_id)
    assert verify_password("recovered-password", user.hashed_password)
    assert user.auth_epoch == 1
    assert user.security_notice is not None and "recovery code" in user.security_notice
    remaining = await _codes(session_factory, account.user_id)
    assert len(remaining) == 10
    assert used not in remaining
    assert len(set(remaining) - set(account.codes)) == 1
    assert account.game.dropped == [account.player_id]
    with pytest.raises(LoggedHTTPException) as reused:
        await _recover(session_factory, account, account.username, used)
    assert reused.value.status_code == 401


@pytest.mark.asyncio
async def test_a_handshake_token_stops_being_current_after_recovery(
    session_factory: async_sessionmaker[AsyncSession], account: _Account
) -> None:
    user_id = str(account.user_id)
    assert await token_session_is_current(user_id, None)

    await _recover(session_factory, account, account.username, account.codes[0])

    assert not await token_session_is_current(user_id, None)
    assert await token_session_is_current(user_id, 1)
    assert not await token_session_is_current(str(uuid.uuid4()), None)


@pytest.mark.asyncio
@pytest.mark.parametrize("wrong_user", [True, False])
async def test_recovery_failures_look_identical_and_change_nothing(
    session_factory: async_sessionmaker[AsyncSession], account: _Account, wrong_user: bool
) -> None:
    username = "no-such-user" if wrong_user else account.username
    code = account.codes[0] if wrong_user else "0000-0000-0000"

    with pytest.raises(LoggedHTTPException) as failed:
        await _recover(session_factory, account, username, code)

    assert failed.value.status_code == 401
    assert failed.value.detail == "Invalid username or recovery code"
    assert (await _load(session_factory, account.user_id)).auth_epoch == 0
    assert sorted(await _codes(session_factory, account.user_id)) == sorted(account.codes)


@pytest.mark.asyncio
async def test_change_password_requires_the_current_one(
    session_factory: async_sessionmaker[AsyncSession], account: _Account
) -> None:
    async with session_factory() as session:
        user = await _load(session_factory, account.user_id)
        wrong = accounts.ChangePasswordRequest(current_password="not-it-at-all", new_password="brand-new-password")
        with pytest.raises(LoggedHTTPException) as failed:
            _ = await accounts.change_password(wrong, user, session, account.container)
        assert failed.value.status_code == 403

        right = accounts.ChangePasswordRequest(current_password=PASSWORD, new_password="brand-new-password")
        _ = await accounts.change_password(right, user, session, account.container)

    changed = await _load(session_factory, account.user_id)
    assert verify_password("brand-new-password", changed.hashed_password)
    assert changed.auth_epoch == 1
    assert account.game.dropped == [account.player_id]


@pytest.mark.asyncio
async def test_viewing_and_regenerating_codes_require_the_password(
    session_factory: async_sessionmaker[AsyncSession], account: _Account
) -> None:
    user = await _load(session_factory, account.user_id)
    async with session_factory() as session:
        with pytest.raises(LoggedHTTPException):
            _ = await accounts.view_recovery_codes(accounts.PasswordRequest(password="wrong-one"), user, session)
        with pytest.raises(LoggedHTTPException):
            _ = await accounts.regenerate_recovery_codes(accounts.PasswordRequest(password="wrong-one"), user, session)

        body = accounts.PasswordRequest(password=PASSWORD)
        viewed = await accounts.view_recovery_codes(body, user, session)
        assert sorted(viewed.recovery_codes) == sorted(account.codes)
        fresh = await accounts.regenerate_recovery_codes(body, user, session)

    assert len(fresh.recovery_codes) == 10
    assert not set(fresh.recovery_codes) & set(account.codes)
    assert sorted(await _codes(session_factory, account.user_id)) == sorted(fresh.recovery_codes)


@pytest.mark.asyncio
async def test_security_notice_is_delivered_once(
    session_factory: async_sessionmaker[AsyncSession], account: _Account
) -> None:
    await _recover(session_factory, account, account.username, account.codes[0])
    async with session_factory() as session:
        first = await account_service.take_security_notice(session, account.user_id)
        second = await account_service.take_security_notice(session, account.user_id)
        await session.commit()
    assert first is not None
    assert second is None


@pytest.mark.asyncio
async def test_delete_account_needs_matching_username_and_removes_everything(
    session_factory: async_sessionmaker[AsyncSession], account: _Account
) -> None:
    user = await _load(session_factory, account.user_id)
    async with session_factory() as session:
        mistyped = accounts.DeleteAccountRequest(password=PASSWORD, confirm_username="someone-else")
        with pytest.raises(LoggedHTTPException):
            _ = await accounts.delete_account(mistyped, user, session, account.container)

        body = accounts.DeleteAccountRequest(password=PASSWORD, confirm_username=account.username.upper())
        _ = await accounts.delete_account(body, user, session, account.container)

    async with session_factory() as session:
        assert await session.get(User, account.user_id) is None
        assert await account_service.get_recovery_codes(session, account.user_id) == []
    assert account.game.removed == [account.player_id]
