"""Unit tests for placeholder email utilities."""

from server.auth.email_utils import is_bogus_email


def test_is_bogus_email() -> None:
    assert is_bogus_email("user@users.example.org") is True
    assert is_bogus_email("user@gmail.com") is False
