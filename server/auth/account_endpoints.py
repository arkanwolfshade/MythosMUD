"""
Account security endpoints: recovery, password change, recovery codes, account deletion.

There is no email and no admin reset: a user who loses both their password and their recovery codes
loses the account.
"""

import uuid
from collections.abc import Sequence
from datetime import UTC, datetime
from typing import Annotated, Protocol, cast

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from ..container import ApplicationContainer
from ..database import get_async_session
from ..dependencies import get_container
from ..exceptions import LoggedHTTPException
from ..models.user import User
from ..schemas.shared.base import SecureBaseModel
from ..structured_logging.enhanced_logging_config import get_logger
from . import account_service
from .argon2_utils import verify_password
from .dependencies import get_current_active_user
from .password_policy import MAX_PASSWORD_LENGTH, NewPassword

logger = get_logger("auth.account_endpoints")

account_router = APIRouter(prefix="/auth", tags=["auth"])

_RECOVERY_FAILED = "Invalid username or recovery code"


class RecoverRequest(SecureBaseModel):
    """Reset a forgotten password with a recovery code."""

    username: str = Field(max_length=255)
    recovery_code: str = Field(max_length=64)
    new_password: NewPassword


class ChangePasswordRequest(SecureBaseModel):
    """Change the password of the signed-in user."""

    current_password: str = Field(max_length=MAX_PASSWORD_LENGTH)
    new_password: NewPassword


class PasswordRequest(SecureBaseModel):
    """Re-enter the password before a sensitive action."""

    password: str = Field(max_length=MAX_PASSWORD_LENGTH)


class DeleteAccountRequest(PasswordRequest):
    """Delete the account; the username is typed again as confirmation."""

    confirm_username: str = Field(max_length=255)


class MessageResponse(BaseModel):
    """Plain acknowledgement."""

    message: str


class RecoveryCodesResponse(BaseModel):
    """The user's unused recovery codes."""

    recovery_codes: list[str]


class _ConnectionManager(Protocol):
    player_websockets: dict[uuid.UUID, list[str]]
    intentional_disconnects: set[uuid.UUID]

    async def disconnect_websocket(self, player_id: uuid.UUID) -> None:
        """Close the character's sockets like a dropped link (grace period applies)."""
        ...

    async def force_disconnect_player(self, player_id: uuid.UUID) -> None:
        """Remove the character from the live game."""
        ...


class _Character(Protocol):
    player_id: uuid.UUID


class _Persistence(Protocol):
    async def get_active_players_by_user_id(self, user_id: str) -> Sequence[_Character]:
        """List the account's characters."""
        ...


async def _connected_characters(
    container: ApplicationContainer, user_id: uuid.UUID
) -> tuple[_ConnectionManager | None, list[uuid.UUID]]:
    manager = cast(_ConnectionManager | None, container.connection_manager)
    persistence = cast(_Persistence | None, container.async_persistence)
    if manager is None or persistence is None:
        return None, []
    characters = await persistence.get_active_players_by_user_id(str(user_id))
    ids = [uuid.UUID(str(character.player_id)) for character in characters]
    return manager, [player_id for player_id in ids if player_id in manager.player_websockets]


async def _drop_connections(container: ApplicationContainer, user_id: uuid.UUID) -> None:
    """Revoked tokens stop new requests; open WebSockets have to be closed explicitly."""
    manager, player_ids = await _connected_characters(container, user_id)
    if manager is not None:
        for player_id in player_ids:
            await manager.disconnect_websocket(player_id)


def _require_password(user: User, password: str, operation: str) -> None:
    # 403, not 401: the session is fine, so the client must not treat this as being signed out.
    if not verify_password(password, user.hashed_password):
        raise LoggedHTTPException(status_code=403, detail="Incorrect password", operation=operation)


def _today() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%d")


@account_router.post("/recover", response_model=MessageResponse)
async def recover_account(
    body: RecoverRequest,
    session: Annotated[AsyncSession, Depends(get_async_session)],
    container: Annotated[ApplicationContainer, Depends(get_container)],
) -> MessageResponse:
    """Set a new password using a recovery code. Rate limited; every failure looks the same."""
    result = await session.execute(text("SELECT get_user_id_by_username_ci(:username)"), {"username": body.username})
    user_id = cast(uuid.UUID | str | None, result.scalar_one_or_none())
    user = await session.get(User, user_id) if user_id else None
    if (
        user is None
        or not user.is_active
        or not await account_service.redeem_recovery_code(session, user.id, body.recovery_code)
    ):
        raise LoggedHTTPException(status_code=401, detail=_RECOVERY_FAILED, operation="recover_account")

    account_id = user.id
    notice = (
        f"Your password was reset with a recovery code on {_today()}. "
        + "The used code was replaced; check your codes under Settings > Account."
    )
    await account_service.set_password(session, account_id, body.new_password, notice)
    await session.commit()
    await _drop_connections(container, account_id)
    logger.info("Password reset with a recovery code", user_id=account_id)
    return MessageResponse(message="Password reset. Sign in with your new password.")


@account_router.post("/password", response_model=MessageResponse)
async def change_password(
    body: ChangePasswordRequest,
    current_user: Annotated[User, Depends(get_current_active_user)],
    session: Annotated[AsyncSession, Depends(get_async_session)],
    container: Annotated[ApplicationContainer, Depends(get_container)],
) -> MessageResponse:
    """Change the password and sign out every session, including this one."""
    _require_password(current_user, body.current_password, "change_password")
    account_id = current_user.id
    await account_service.set_password(
        session, account_id, body.new_password, f"Your password was changed on {_today()}."
    )
    await session.commit()
    await _drop_connections(container, account_id)
    logger.info("Password changed", user_id=account_id)
    return MessageResponse(message="Password changed. Sign in again.")


@account_router.post("/recovery-codes", response_model=RecoveryCodesResponse)
async def view_recovery_codes(
    body: PasswordRequest,
    current_user: Annotated[User, Depends(get_current_active_user)],
    session: Annotated[AsyncSession, Depends(get_async_session)],
) -> RecoveryCodesResponse:
    """Show the unused codes after re-checking the password."""
    _require_password(current_user, body.password, "view_recovery_codes")
    codes = await account_service.get_recovery_codes(session, current_user.id)
    return RecoveryCodesResponse(recovery_codes=codes)


@account_router.post("/recovery-codes/regenerate", response_model=RecoveryCodesResponse)
async def regenerate_recovery_codes(
    body: PasswordRequest,
    current_user: Annotated[User, Depends(get_current_active_user)],
    session: Annotated[AsyncSession, Depends(get_async_session)],
) -> RecoveryCodesResponse:
    """Invalidate every code and issue a new set."""
    _require_password(current_user, body.password, "regenerate_recovery_codes")
    codes = await account_service.replace_recovery_codes(session, current_user.id)
    await session.commit()
    return RecoveryCodesResponse(recovery_codes=codes)


@account_router.post("/account/delete", response_model=MessageResponse)
async def delete_account(
    body: DeleteAccountRequest,
    current_user: Annotated[User, Depends(get_current_active_user)],
    session: Annotated[AsyncSession, Depends(get_async_session)],
    container: Annotated[ApplicationContainer, Depends(get_container)],
) -> MessageResponse:
    """Permanently delete the account and its characters."""
    _require_password(current_user, body.password, "delete_account")
    if body.confirm_username.casefold() != current_user.username.casefold():
        raise LoggedHTTPException(status_code=400, detail="Username does not match", operation="delete_account")

    account_id = current_user.id
    manager, player_ids = await _connected_characters(container, account_id)
    if manager is not None:
        # Take the characters out of the live game before their rows disappear.
        for player_id in player_ids:
            manager.intentional_disconnects.add(player_id)
            try:
                await manager.force_disconnect_player(player_id)
            finally:
                manager.intentional_disconnects.discard(player_id)
    await account_service.delete_account(session, account_id)
    await session.commit()
    logger.info("Account deleted", user_id=account_id)
    return MessageResponse(message="Account deleted.")
