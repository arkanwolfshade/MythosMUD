"""Tests for account recovery code generation, normalization and encryption."""

import re

import pytest

from server.auth import recovery_codes

CODE_SHAPE = re.compile(r"^[0-9A-HJKMNP-TV-Z]{4}-[0-9A-HJKMNP-TV-Z]{4}-[0-9A-HJKMNP-TV-Z]{4}$")


def test_generate_code_is_three_crockford_groups_and_not_repeated() -> None:
    codes = {recovery_codes.generate_code() for _ in range(200)}
    assert len(codes) == 200
    assert all(CODE_SHAPE.match(code) for code in codes)


@pytest.mark.parametrize("typed", ["abcd-1100-zzzz", " ABCD 1100 ZZZZ ", "abcdiLooZZZZ"])
def test_codes_match_ignores_case_separators_and_lookalikes(typed: str) -> None:
    assert recovery_codes.codes_match(typed, "ABCD-1100-ZZZZ")


@pytest.mark.parametrize("typed", ["", "ABCD-1100-ZZZY", "ABCD-1100", "éééé-éééé-éééé"])
def test_codes_match_rejects_other_input(typed: str) -> None:
    assert not recovery_codes.codes_match(typed, "ABCD-1100-ZZZZ")


def test_encrypt_round_trips_and_hides_the_code() -> None:
    ciphertext = recovery_codes.encrypt_code("ABCD-1100-ZZZZ")
    assert "ABCD" not in ciphertext
    assert recovery_codes.decrypt_code(ciphertext) == "ABCD-1100-ZZZZ"


@pytest.mark.parametrize("value", ["", "dev-recovery-key"])
def test_validate_key_refuses_missing_or_dev_key(monkeypatch: pytest.MonkeyPatch, value: str) -> None:
    monkeypatch.setenv("MYTHOSMUD_RECOVERY_CODE_KEY", value)
    with pytest.raises(ValueError, match="MYTHOSMUD_RECOVERY_CODE_KEY"):
        _ = recovery_codes.validate_recovery_code_key()


REAL_KEY = "q7Zk2vXn9RtLw4HbYc8EsUa3MdFg6JpV"  # 32 chars, not a placeholder or test prefix
PLACEHOLDERS = [
    "CHANGE_THIS_TO_PRODUCTION_RECOVERY_CODE_KEY",
    "local-recovery-code-key-change-this-in-production",
    "test-recovery-code-key-for-development",
    "e2e-test-recovery-code-key",
    "short-but-random-k3y",
]


def _declare(monkeypatch: pytest.MonkeyPatch, *, logging: str | None = None, mythos: str | None = None) -> None:
    """Set exactly the environment variables the process would carry (None = unset)."""
    for name, value in (("LOGGING_ENVIRONMENT", logging), ("MYTHOSMUD_ENV", mythos)):
        if value is None:
            monkeypatch.delenv(name, raising=False)
        else:
            monkeypatch.setenv(name, value)


# Fail closed: only a positive "I am not production" relaxes the rule.
@pytest.mark.parametrize(
    ("logging", "mythos"),
    [
        ("production", None),
        (None, "production"),
        (None, None),  # nothing declared
        ("staging", None),  # not a known non-production name
        ("", None),
        ("local", "production"),  # one source says production: refuse
        ("production", "local"),
    ],
)
@pytest.mark.parametrize("value", PLACEHOLDERS)
def test_a_placeholder_key_is_refused_unless_a_non_production_environment_is_declared(
    monkeypatch: pytest.MonkeyPatch, logging: str | None, mythos: str | None, value: str
) -> None:
    _declare(monkeypatch, logging=logging, mythos=mythos)
    monkeypatch.setenv("MYTHOSMUD_RECOVERY_CODE_KEY", value)
    with pytest.raises(ValueError, match="real secret"):
        _ = recovery_codes.validate_recovery_code_key()


@pytest.mark.parametrize(
    ("logging", "mythos"),
    [("local", None), ("e2e_test", None), ("unit_test", None), (None, "local"), (" Local ", "e2e_test")],
)
def test_a_declared_non_production_environment_keeps_accepting_placeholder_keys(
    monkeypatch: pytest.MonkeyPatch, logging: str | None, mythos: str | None
) -> None:
    _declare(monkeypatch, logging=logging, mythos=mythos)
    monkeypatch.setenv("MYTHOSMUD_RECOVERY_CODE_KEY", "test-recovery-code-key-for-development")
    assert recovery_codes.validate_recovery_code_key() == "test-recovery-code-key-for-development"


@pytest.mark.parametrize("logging", ["production", None, "local"])
@pytest.mark.parametrize("value", [REAL_KEY, "q7Zk2vXn9RtLw4Hb-test-Yc8EsUa3MdFg6JpV"])
def test_a_real_key_is_accepted_whatever_the_environment(
    monkeypatch: pytest.MonkeyPatch, logging: str | None, value: str
) -> None:
    _declare(monkeypatch, logging=logging)
    monkeypatch.setenv("MYTHOSMUD_RECOVERY_CODE_KEY", value)
    assert recovery_codes.validate_recovery_code_key() == value
