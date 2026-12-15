"""
Database operations for account security.

Everything goes through db/procedures/user_accounts.sql. Callers own the transaction and commit.
"""

import uuid
from typing import cast

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from . import recovery_codes
from .argon2_utils import hash_password


async def _add_code(session: AsyncSession, user_id: uuid.UUID) -> str:
    code = recovery_codes.generate_code()
    _ = await session.execute(
        text("SELECT add_recovery_code(:user_id, :ciphertext)"),
        {"user_id": user_id, "ciphertext": recovery_codes.encrypt_code(code)},
    )
    return code


async def issue_recovery_codes(session: AsyncSession, user_id: uuid.UUID) -> list[str]:
    """Create a full set of codes and return them in plaintext."""
    return [await _add_code(session, user_id) for _ in range(recovery_codes.CODE_COUNT)]


async def _stored_codes(session: AsyncSession, user_id: uuid.UUID) -> list[tuple[uuid.UUID, str]]:
    result = await session.execute(
        text("SELECT id, ciphertext FROM get_recovery_codes(:user_id)"), {"user_id": user_id}
    )
    rows = cast(list[tuple[uuid.UUID, str]], result.tuples().all())
    return [(code_id, recovery_codes.decrypt_code(ciphertext)) for code_id, ciphertext in rows]


async def get_recovery_codes(session: AsyncSession, user_id: uuid.UUID) -> list[str]:
    """Return the user's unused codes."""
    return [code for _, code in await _stored_codes(session, user_id)]


async def replace_recovery_codes(
    session: AsyncSession, user_id: uuid.UUID
) -> list[
    str
]:  # lizard: allow (service step for the regenerate endpoint; the guard counts callers only within the changed files)
    """Invalidate every existing code and issue a new set."""
    _ = await session.execute(text("SELECT delete_recovery_codes(:user_id)"), {"user_id": user_id})
    return await issue_recovery_codes(session, user_id)


async def redeem_recovery_code(session: AsyncSession, user_id: uuid.UUID, typed: str) -> bool:
    """Burn the matching code and issue its replacement. False when nothing matches."""
    for code_id, code in await _stored_codes(session, user_id):
        if recovery_codes.codes_match(typed, code):
            deleted = await session.execute(text("SELECT delete_recovery_code(:id)"), {"id": code_id})
            if not cast(bool, deleted.scalar_one()):
                return False
            _ = await _add_code(session, user_id)
            return True
    return False


async def set_password(session: AsyncSession, user_id: uuid.UUID, new_password: str, notice: str) -> None:
    """Store the new password, revoke all sessions and queue a notice for the next login."""
    _ = await session.execute(
        text("SELECT set_user_password(:user_id, :hashed_password, :notice)"),
        {"user_id": user_id, "hashed_password": hash_password(new_password), "notice": notice},
    )


async def take_security_notice(session: AsyncSession, user_id: uuid.UUID) -> str | None:
    """Return and clear the pending notice."""
    result = await session.execute(text("SELECT take_security_notice(:user_id)"), {"user_id": user_id})
    return cast(str | None, result.scalar_one())


async def delete_account(session: AsyncSession, user_id: uuid.UUID) -> None:
    """Delete the user and everything that belongs to them."""
    _ = await session.execute(text("SELECT delete_user_account(:user_id)"), {"user_id": user_id})
