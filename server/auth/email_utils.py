"""
Placeholder email addresses.

FastAPI Users requires every account to have an email. MythosMUD collects none, so each account gets
a random address on a reserved domain (RFC 2606) that can never receive mail.
"""

import uuid

# example.org rather than .invalid: pydantic's EmailStr rejects .invalid when the user is read back.
_PLACEHOLDER_DOMAIN = "@users.example.org"
# Accounts created before the change.
_LEGACY_DOMAIN = "@wolfshade.org"


def placeholder_email() -> str:
    """Return a unique address that identifies nobody."""
    return f"{uuid.uuid4()}{_PLACEHOLDER_DOMAIN}"


def is_bogus_email(email: str) -> bool:
    """True when the address is one this system generated."""
    return email.endswith((_PLACEHOLDER_DOMAIN, _LEGACY_DOMAIN))
