"""Unit tests for restart-invalidating JWT strategy."""

import uuid
from unittest.mock import AsyncMock, MagicMock

import pytest

from server.auth.jwt_strategy import RestartInvalidatingJWTStrategy
from server.auth.token_epoch import get_auth_epoch, set_auth_epoch
from server.auth_utils import create_access_token
from server.models.user import User

# HS256: use 32+ byte secret so PyJWT does not emit InsecureKeyLengthWarning (RFC 7518).
_JWT_STRATEGY_TEST_SECRET = "0123456789abcdef0123456789abcdef"


@pytest.mark.asyncio
async def test_read_token_rejects_wrong_epoch():
    """Tokens with srv claim different from current epoch are rejected."""
    set_auth_epoch("current-epoch")

    strategy = RestartInvalidatingJWTStrategy(
        secret=_JWT_STRATEGY_TEST_SECRET,
        lifetime_seconds=3600,
        token_audience=["fastapi-users:auth"],
    )

    # Create a valid JWT payload but with wrong epoch (simulate pre-restart token)
    from fastapi_users.jwt import generate_jwt

    wrong_epoch_data = {
        "sub": str(uuid.uuid4()),
        "aud": ["fastapi-users:auth"],
        "srv": "old-epoch-from-before-restart",
    }
    token = generate_jwt(wrong_epoch_data, _JWT_STRATEGY_TEST_SECRET, 3600)

    user_manager = MagicMock()
    user_manager.parse_id = MagicMock(return_value=uuid.uuid4())
    user_manager.get = AsyncMock(return_value=MagicMock())

    result = await strategy.read_token(token, user_manager)

    assert result is None
    user_manager.get.assert_not_awaited()


@pytest.mark.asyncio
async def test_read_token_rejects_missing_epoch():
    """Tokens without srv claim (issued before restart invalidation) are rejected."""
    set_auth_epoch("current-epoch")

    strategy = RestartInvalidatingJWTStrategy(
        secret=_JWT_STRATEGY_TEST_SECRET,
        lifetime_seconds=3600,
        token_audience=["fastapi-users:auth"],
    )

    from fastapi_users.jwt import generate_jwt

    no_epoch_data = {"sub": str(uuid.uuid4()), "aud": ["fastapi-users:auth"]}
    token = generate_jwt(no_epoch_data, _JWT_STRATEGY_TEST_SECRET, 3600)

    user_manager = MagicMock()
    result = await strategy.read_token(token, user_manager)

    assert result is None


@pytest.mark.asyncio
async def test_read_token_accepts_matching_epoch():
    """Tokens with srv matching current epoch are accepted (user lookup proceeds)."""
    set_auth_epoch("matching-epoch")

    strategy = RestartInvalidatingJWTStrategy(
        secret=_JWT_STRATEGY_TEST_SECRET,
        lifetime_seconds=3600,
        token_audience=["fastapi-users:auth"],
    )

    from fastapi_users.jwt import generate_jwt

    user_id = uuid.uuid4()
    correct_data = {
        "sub": str(user_id),
        "aud": ["fastapi-users:auth"],
        "srv": get_auth_epoch(),
    }
    token = generate_jwt(correct_data, _JWT_STRATEGY_TEST_SECRET, 3600)

    mock_user = MagicMock(auth_epoch=0)
    user_manager = MagicMock()
    user_manager.parse_id = MagicMock(return_value=user_id)
    user_manager.get = AsyncMock(return_value=mock_user)

    result = await strategy.read_token(token, user_manager)

    assert result is mock_user
    user_manager.get.assert_awaited_once()


@pytest.mark.asyncio
@pytest.mark.parametrize(("claim", "accepted"), [(2, True), (1, False), (None, False)])
async def test_read_token_rejects_tokens_from_before_a_password_change(claim: int | None, accepted: bool) -> None:
    """A per-user auth epoch claim older than the user's current epoch is a revoked session."""
    set_auth_epoch("matching-epoch")
    strategy: RestartInvalidatingJWTStrategy[User, uuid.UUID] = RestartInvalidatingJWTStrategy(
        secret=_JWT_STRATEGY_TEST_SECRET, lifetime_seconds=3600, token_audience=["fastapi-users:auth"]
    )
    data: dict[str, object] = {"sub": str(uuid.uuid4()), "aud": ["fastapi-users:auth"], "srv": get_auth_epoch()}
    if claim is not None:
        data["ae"] = claim
    user = MagicMock(auth_epoch=2)
    user_manager = MagicMock()
    user_manager.get = AsyncMock(return_value=user)

    token = create_access_token(data, secret_key=_JWT_STRATEGY_TEST_SECRET)
    result = await strategy.read_token(token, user_manager)

    assert (result is user) is accepted
