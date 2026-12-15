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


def validate_recovery_code_key() -> str:
    """Return the configured key, refusing a missing or development value."""
    key = os.getenv("MYTHOSMUD_RECOVERY_CODE_KEY")
    if not key or key.startswith("dev-"):
        raise ValueError("MYTHOSMUD_RECOVERY_CODE_KEY must be set to a secure value (not starting with 'dev-')")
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
