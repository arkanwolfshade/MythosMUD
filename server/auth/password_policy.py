"""The one password rule, shared by registration, password change and recovery."""

from typing import Annotated

from pydantic import AfterValidator

# Maximum length matches argon2_utils.py to prevent DoS attacks
MAX_PASSWORD_LENGTH = 1024


def validate_new_password(value: str) -> str:
    """Validate password length and content."""
    if not value or not value.strip():
        raise ValueError("Password cannot be empty")
    if len(value) < 8:
        raise ValueError("Password must be at least 8 characters long")
    if len(value) > MAX_PASSWORD_LENGTH:
        raise ValueError(f"Password must not exceed {MAX_PASSWORD_LENGTH} characters")
    return value


# Field type for any request that sets a password.
NewPassword = Annotated[str, AfterValidator(validate_new_password)]
