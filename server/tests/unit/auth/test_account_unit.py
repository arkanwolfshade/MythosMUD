"""
Unit tests for the account service and endpoints, run against an in-memory stand-in for the account
procedures (db/procedures/user_accounts.sql). The same flows run against the real procedures in
server/tests/integration/test_account_recovery_flow.py.
"""

import re
import uuid
from types import SimpleNamespace
from typing import cast, final

import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from server.auth import account_endpoints as accounts
from server.auth import account_service, session_revocation
from server.auth.argon2_utils import hash_password, verify_password
from server.container import ApplicationContainer
from server.exceptions import LoggedHTTPException
from server.models.user import User

PASSWORD = "original-password"
_FUNCTION = re.compile(r"(\w+)\(")


@final
class _Result:
    def __init__(self, value: object = None, rows: list[tuple[uuid.UUID, str]] | None = None) -> None:
        self._value = value
        self._rows = rows or []

    def scalar_one(self) -> object:
        return self._value

    def scalar_one_or_none(self) -> object:
        return self._value

    def tuples(self) -> "_Result":
        return self

    def all(self) -> list[tuple[uuid.UUID, str]]:
        return self._rows


@final
class _Db:
    """Just enough of the account procedures: one user table, one recovery-code table."""

    def __init__(self) -> None:
        self.users: dict[uuid.UUID, User] = {}
        self.codes: list[tuple[uuid.UUID, str]] = []
        self.notices: dict[uuid.UUID, str] = {}
        self.epochs: dict[uuid.UUID, int] = {}
        self.deleted: list[uuid.UUID] = []
        self.commits = 0
        self.lose_the_race = False

    async def execute(self, clause: object, params: dict[str, object]) -> _Result:
        sql = str(clause).split("SELECT", 1)[1]
        match = _FUNCTION.search(sql)
        assert match is not None
        return self._call(match.group(1), params)

    def _call(self, name: str, params: dict[str, object]) -> _Result:
        user_id = cast(uuid.UUID, params.get("user_id"))
        if name == "add_recovery_code":
            self.codes.append((uuid.uuid4(), cast(str, params["ciphertext"])))
        elif name == "get_recovery_codes":
            return _Result(rows=list(self.codes))
        elif name == "delete_recovery_codes":
            self.codes.clear()
        elif name == "delete_recovery_code":
            burned = not self.lose_the_race
            self.codes = [row for row in self.codes if row[0] != params["id"] or not burned]
            return _Result(burned)
        elif name == "set_user_password":
            self.users[user_id].hashed_password = cast(str, params["hashed_password"])
            self.notices[user_id] = cast(str, params["notice"])
            self.epochs[user_id] = self.epochs.get(user_id, 0) + 1
        elif name == "take_security_notice":
            return _Result(self.notices.pop(user_id, None))
        elif name == "delete_user_account":
            self.deleted.append(user_id)
        elif name == "get_user_id_by_username_ci":
            lowered = cast(str, params["username"]).lower()
            return _Result(next((u.id for u in self.users.values() if u.username.lower() == lowered), None))
        elif name == "get_user_auth_epoch":
            # users.auth_epoch defaults to 0; an unknown user has no row at all.
            return _Result(self.epochs.get(user_id, 0) if user_id in self.users else None)
        return _Result()

    async def get(self, _model: type[User], user_id: uuid.UUID) -> User | None:
        return self.users.get(user_id)

    async def commit(self) -> None:
        self.commits += 1

    def session(self) -> AsyncSession:
        return cast(AsyncSession, cast(object, self))


@final
class _Game:
    def __init__(self, player_id: uuid.UUID, *, failing: bool = False) -> None:
        self.player_websockets: dict[uuid.UUID, list[str]] = {player_id: ["conn"]}
        self.intentional_disconnects: set[uuid.UUID] = set()
        self.dropped: list[uuid.UUID] = []
        self.removed: list[uuid.UUID] = []
        self.seen_intentional: list[bool] = []
        self._failing = failing

    async def disconnect_websocket(self, player_id: uuid.UUID) -> None:
        self.dropped.append(player_id)

    async def force_disconnect_player(self, player_id: uuid.UUID) -> None:
        self.seen_intentional.append(player_id in self.intentional_disconnects)
        if self._failing:
            raise RuntimeError("socket already gone")
        self.removed.append(player_id)


def _user(db: _Db, *, active: bool = True) -> User:
    user = User(
        id=uuid.uuid4(),
        username="Keeper",
        display_name="Keeper",
        email=f"{uuid.uuid4()}@users.example.org",
        hashed_password=hash_password(PASSWORD),
        is_active=active,
        is_superuser=False,
        is_verified=False,
    )
    db.users[user.id] = user
    return user


def _container(game: _Game | None, player_id: uuid.UUID | None = None) -> ApplicationContainer:
    async def characters(_user_id: str) -> list[SimpleNamespace]:
        return [SimpleNamespace(player_id=player_id)]

    persistence = None if game is None else SimpleNamespace(get_active_players_by_user_id=characters)
    return cast(
        ApplicationContainer,
        cast(object, SimpleNamespace(connection_manager=game, async_persistence=persistence)),
    )


@pytest.fixture
def db() -> _Db:
    return _Db()


@pytest.mark.asyncio
async def test_issued_codes_are_stored_and_read_back(db: _Db) -> None:
    user = _user(db)

    issued = await account_service.issue_recovery_codes(db.session(), user.id)

    assert len(issued) == 10
    assert sorted(await account_service.get_recovery_codes(db.session(), user.id)) == sorted(issued)


@pytest.mark.asyncio
async def test_replacing_codes_invalidates_every_old_one(db: _Db) -> None:
    user = _user(db)
    old = await account_service.issue_recovery_codes(db.session(), user.id)

    new = await account_service.replace_recovery_codes(db.session(), user.id)

    assert len(new) == 10 and not set(new) & set(old)
    assert sorted(await account_service.get_recovery_codes(db.session(), user.id)) == sorted(new)


@pytest.mark.asyncio
async def test_redeeming_burns_that_code_and_adds_one_replacement(db: _Db) -> None:
    user = _user(db)
    issued = await account_service.issue_recovery_codes(db.session(), user.id)

    assert await account_service.redeem_recovery_code(db.session(), user.id, issued[4].lower().replace("-", " "))

    remaining = await account_service.get_recovery_codes(db.session(), user.id)
    assert len(remaining) == 10 and issued[4] not in remaining
    assert len(set(remaining) - set(issued)) == 1


@pytest.mark.asyncio
async def test_redeeming_an_unknown_code_changes_nothing(db: _Db) -> None:
    user = _user(db)
    issued = await account_service.issue_recovery_codes(db.session(), user.id)

    assert not await account_service.redeem_recovery_code(db.session(), user.id, "0000-0000-0000")

    assert sorted(await account_service.get_recovery_codes(db.session(), user.id)) == sorted(issued)


@pytest.mark.asyncio
async def test_a_code_spent_by_a_concurrent_request_gets_no_replacement(db: _Db) -> None:
    user = _user(db)
    issued = await account_service.issue_recovery_codes(db.session(), user.id)
    db.lose_the_race = True

    assert not await account_service.redeem_recovery_code(db.session(), user.id, issued[0])

    assert len(db.codes) == 10


@pytest.mark.asyncio
async def test_a_new_password_revokes_sessions_and_leaves_one_notice(db: _Db) -> None:
    user = _user(db)

    await account_service.set_password(db.session(), user.id, "brand-new-password", "Changed.")

    assert verify_password("brand-new-password", user.hashed_password)
    assert db.epochs[user.id] == 1
    assert await account_service.take_security_notice(db.session(), user.id) == "Changed."
    assert await account_service.take_security_notice(db.session(), user.id) is None


@pytest.mark.asyncio
async def test_recover_resets_the_password_and_drops_open_sockets(db: _Db) -> None:
    user, player_id = _user(db), uuid.uuid4()
    codes = await account_service.issue_recovery_codes(db.session(), user.id)
    game = _Game(player_id)
    body = accounts.RecoverRequest(username="KEEPER", recovery_code=codes[0], new_password="recovered-password")

    response = await accounts.recover_account(body, db.session(), _container(game, player_id))

    assert "Sign in" in response.message
    assert verify_password("recovered-password", user.hashed_password)
    assert "recovery code" in db.notices[user.id]
    assert db.commits == 1 and game.dropped == [player_id]


@pytest.mark.asyncio
@pytest.mark.parametrize("failure", ["unknown_user", "inactive", "wrong_code"])
async def test_every_recovery_failure_looks_the_same_and_changes_nothing(db: _Db, failure: str) -> None:
    user = _user(db, active=failure != "inactive")
    codes = await account_service.issue_recovery_codes(db.session(), user.id)
    username = "nobody" if failure == "unknown_user" else user.username
    code = "0000-0000-0000" if failure == "wrong_code" else codes[0]
    body = accounts.RecoverRequest(username=username, recovery_code=code, new_password="recovered-password")

    with pytest.raises(LoggedHTTPException) as refused:
        _ = await accounts.recover_account(body, db.session(), _container(None))

    assert refused.value.status_code == 401 and refused.value.detail == "Invalid username or recovery code"
    assert verify_password(PASSWORD, user.hashed_password) and db.commits == 0 and not db.epochs


@pytest.mark.asyncio
async def test_changing_the_password_needs_the_current_one(db: _Db) -> None:
    user = _user(db)
    wrong = accounts.ChangePasswordRequest(current_password="not-it-at-all", new_password="brand-new-password")

    with pytest.raises(LoggedHTTPException) as refused:
        _ = await accounts.change_password(wrong, user, db.session(), _container(None))

    assert refused.value.status_code == 403 and verify_password(PASSWORD, user.hashed_password)


@pytest.mark.asyncio
async def test_changing_the_password_signs_out_open_sockets(db: _Db) -> None:
    user, player_id = _user(db), uuid.uuid4()
    game = _Game(player_id)
    body = accounts.ChangePasswordRequest(current_password=PASSWORD, new_password="brand-new-password")

    _ = await accounts.change_password(body, user, db.session(), _container(game, player_id))

    assert verify_password("brand-new-password", user.hashed_password)
    assert "password was changed" in db.notices[user.id]
    assert game.dropped == [player_id] and db.commits == 1


@pytest.mark.asyncio
async def test_viewing_and_replacing_codes_need_the_password(db: _Db) -> None:
    user = _user(db)
    issued = await account_service.issue_recovery_codes(db.session(), user.id)
    wrong, right = accounts.PasswordRequest(password="not-it-at-all"), accounts.PasswordRequest(password=PASSWORD)

    for action in (accounts.view_recovery_codes, accounts.regenerate_recovery_codes):
        with pytest.raises(LoggedHTTPException) as refused:
            _ = await action(wrong, user, db.session())
        assert refused.value.status_code == 403
    viewed = await accounts.view_recovery_codes(right, user, db.session())
    replaced = await accounts.regenerate_recovery_codes(right, user, db.session())

    assert sorted(viewed.recovery_codes) == sorted(issued)
    assert len(replaced.recovery_codes) == 10 and not set(replaced.recovery_codes) & set(issued)
    assert db.commits == 1


@pytest.mark.asyncio
async def test_deleting_needs_the_password_and_the_typed_username(db: _Db) -> None:
    user = _user(db)

    with pytest.raises(LoggedHTTPException) as wrong_password:
        _ = await accounts.delete_account(
            accounts.DeleteAccountRequest(password="not-it-at-all", confirm_username="keeper"),
            user,
            db.session(),
            _container(None),
        )
    with pytest.raises(LoggedHTTPException) as wrong_name:
        _ = await accounts.delete_account(
            accounts.DeleteAccountRequest(password=PASSWORD, confirm_username="someone"),
            user,
            db.session(),
            _container(None),
        )

    assert (wrong_password.value.status_code, wrong_name.value.status_code) == (403, 400)
    assert not db.deleted


@pytest.mark.asyncio
async def test_deleting_removes_live_characters_before_the_rows(db: _Db) -> None:
    user, player_id = _user(db), uuid.uuid4()
    game = _Game(player_id)

    response = await accounts.delete_account(
        accounts.DeleteAccountRequest(password=PASSWORD, confirm_username="KEEPER"),
        user,
        db.session(),
        _container(game, player_id),
    )

    assert response.message == "Account deleted."
    assert game.removed == [player_id] and game.seen_intentional == [True]
    assert not game.intentional_disconnects
    assert db.deleted == [user.id] and db.commits == 1


@pytest.mark.asyncio
async def test_a_failed_disconnect_keeps_the_account_and_clears_the_marker(db: _Db) -> None:
    user, player_id = _user(db), uuid.uuid4()
    game = _Game(player_id, failing=True)

    with pytest.raises(RuntimeError):
        _ = await accounts.delete_account(
            accounts.DeleteAccountRequest(password=PASSWORD, confirm_username="keeper"),
            user,
            db.session(),
            _container(game, player_id),
        )

    assert not db.deleted and not game.intentional_disconnects


@pytest.mark.asyncio
async def test_a_stale_token_is_rejected_after_the_epoch_moves(db: _Db, monkeypatch: pytest.MonkeyPatch) -> None:
    user = _user(db)

    class _Scope:
        async def __aenter__(self) -> AsyncSession:
            return db.session()

        async def __aexit__(self, *_exc: object) -> None:
            return None

    monkeypatch.setattr(session_revocation, "get_session_maker", lambda: _Scope)

    assert await session_revocation.token_session_is_current(str(user.id), None)
    await account_service.set_password(db.session(), user.id, "brand-new-password", "Changed.")
    assert not await session_revocation.token_session_is_current(str(user.id), None)
    assert await session_revocation.token_session_is_current(str(user.id), 1)
    assert not await session_revocation.token_session_is_current(str(uuid.uuid4()), 1)
