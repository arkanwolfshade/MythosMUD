"""
Account recovery codes: generation, comparison and encryption at rest.

Codes are stored encrypted rather than hashed because a signed-in user can view them again
(after re-entering their password).
"""

import base64
import hashlib
import hmac
import os
import secrets

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

CODE_COUNT = 10
_NONCE_LENGTH = 12

# Crockford base32: no I, L, O or U, so a code written on paper survives being retyped.
_ALPHABET = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"
_GROUPS = 3
_GROUP_LENGTH = 4
_LOOKALIKES = str.maketrans({"O": "0", "I": "1", "L": "1", "-": None, " ": None})


def generate_code() -> str:
    """Return a new random code shaped XXXX-XXXX-XXXX (60 bits)."""
    return "-".join("".join(secrets.choice(_ALPHABET) for _ in range(_GROUP_LENGTH)) for _ in range(_GROUPS))


def _normalize(code: str) -> bytes:
    return code.upper().translate(_LOOKALIKES).encode("utf-8")


def codes_match(typed: str, stored: str) -> bool:
    """Constant-time comparison that forgives case, separators and look-alike characters."""
    return hmac.compare_digest(_normalize(typed), _normalize(stored))


# The prefixes the example env files and CI start with, and their "CHANGE_THIS" placeholder. Prefixes are anchored
# so a random key that happens to contain "test-" somewhere is not refused.
_NON_PRODUCTION_PREFIXES = ("test-", "e2e-", "local-")
_PLACEHOLDERS = ("change_this", "change-this")
_PRODUCTION_MIN_LENGTH = 32
_NON_PRODUCTION_ENVIRONMENTS = frozenset({"local", "e2e_test", "unit_test"})


def _declared_non_production() -> bool:
    """True only when the process says, in so many words, that it is not production.

    Fails closed: an unset, empty, unknown or conflicting declaration counts as production, because a
    deploy that forgets LOGGING_ENVIRONMENT must not be able to run on a published example key.
    """
    declared = [
        value.strip().lower()
        for value in (os.getenv("MYTHOSMUD_ENV"), os.getenv("LOGGING_ENVIRONMENT"))
        if value and value.strip()
    ]
    return bool(declared) and all(value in _NON_PRODUCTION_ENVIRONMENTS for value in declared)


def validate_recovery_code_key() -> str:
    """Return the configured key, refusing a missing or development value.

    Placeholder and test keys (published in this repo, so they protect nothing) are accepted only where a
    non-production environment is declared; everywhere else the key must be a real secret.
    """
    key = os.getenv("MYTHOSMUD_RECOVERY_CODE_KEY")
    if not key or key.startswith("dev-"):
        raise ValueError("MYTHOSMUD_RECOVERY_CODE_KEY must be set to a secure value (not starting with 'dev-')")
    if not _declared_non_production():
        lowered = key.lower()
        placeholder = lowered.startswith(_NON_PRODUCTION_PREFIXES) or any(text in lowered for text in _PLACEHOLDERS)
        if len(key) < _PRODUCTION_MIN_LENGTH or placeholder:
            raise ValueError(
                "MYTHOSMUD_RECOVERY_CODE_KEY must be a real secret unless LOGGING_ENVIRONMENT declares local, "
                + f"e2e_test or unit_test: at least {_PRODUCTION_MIN_LENGTH} characters, not a placeholder or "
                + "a test/e2e/local example value"
            )
    return key


def _cipher() -> AESGCM:
    # AES-256 wants exactly 32 bytes; hashing lets the env var be any long random string.
    return AESGCM(hashlib.sha256(validate_recovery_code_key().encode("utf-8")).digest())


def encrypt_code(code: str) -> str:
    """Encrypt a code for storage (AES-256-GCM, random nonce prefixed)."""
    nonce = secrets.token_bytes(_NONCE_LENGTH)
    return base64.b64encode(nonce + _cipher().encrypt(nonce, code.encode("utf-8"), None)).decode("ascii")


def decrypt_code(ciphertext: str) -> str:
    """Decrypt a stored code."""
    raw = base64.b64decode(ciphertext)
    return _cipher().decrypt(raw[:_NONCE_LENGTH], raw[_NONCE_LENGTH:], None).decode("utf-8")
