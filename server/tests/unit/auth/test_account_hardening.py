"""Account surface rules: no email collected, and no back door for changing a password."""

import pytest
from pydantic import ValidationError

from server.auth.email_utils import is_bogus_email, placeholder_email
from server.auth.endpoints import UserCreate, UserRead, UserUpdate
from server.auth.password_policy import MAX_PASSWORD_LENGTH, validate_new_password


@pytest.mark.parametrize(
    "payload", [{"password": "brand-new-password"}, {"email": "someone@example.com"}], ids=["password", "email"]
)
def test_patch_users_me_cannot_change_password_or_email(payload: dict[str, str]) -> None:
    """PATCH /users/me needs only a bearer token, so it must not reach these fields."""
    with pytest.raises(ValidationError):
        _ = UserUpdate.model_validate(payload)


def test_patch_users_me_still_accepts_a_username() -> None:
    assert UserUpdate.model_validate({"username": "newname"}).username == "newname"


def test_registration_does_not_accept_an_email() -> None:
    with pytest.raises(ValidationError):
        _ = UserCreate.model_validate(
            {"username": "u", "password": "testpass123", "invite_code": "code", "email": "a@example.com"}
        )


def test_placeholder_email_is_unique_undeliverable_and_readable_back() -> None:
    first, second = placeholder_email(), placeholder_email()
    assert first != second
    assert first.endswith("@users.example.org")
    assert is_bogus_email(first)
    # EmailStr rejects some reserved domains (.invalid); the address must survive serialization.
    read = UserRead.model_validate({"id": "6f9619ff-8b86-4d01-b42d-00c04fc964ff", "email": first, "username": "u"})
    assert read.email == first


def test_legacy_placeholder_addresses_still_count_as_bogus() -> None:
    assert is_bogus_email("someone@wolfshade.org")
    assert not is_bogus_email("someone@gmail.com")


@pytest.mark.parametrize("password", ["", "        ", "short", "x" * (MAX_PASSWORD_LENGTH + 1)])
def test_unusable_new_passwords_are_rejected(password: str) -> None:
    with pytest.raises(ValueError):
        _ = validate_new_password(password)
