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
