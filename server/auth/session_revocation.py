"""
Per-user session revocation.

Access tokens carry the user's auth_epoch in the "ae" claim. A password change or recovery bumps
users.auth_epoch, which rejects every token issued before it.
"""

import uuid
from typing import cast

from sqlalchemy import text

from ..database import get_session_maker

AUTH_EPOCH_CLAIM = "ae"


def session_is_current(claim: object, user_auth_epoch: int) -> bool:
    """True when a token's auth-epoch claim still matches the user (a missing claim means epoch 0)."""
    return (0 if claim is None else claim) == user_auth_epoch


async def token_session_is_current(user_id: str, claim: object) -> bool:
    """Same check for callers holding only a decoded token (the WebSocket handshake)."""
    async with get_session_maker()() as session:
        result = await session.execute(text("SELECT get_user_auth_epoch(:user_id)"), {"user_id": uuid.UUID(user_id)})
        epoch = cast(int | None, result.scalar_one())
    return epoch is not None and session_is_current(claim, epoch)
