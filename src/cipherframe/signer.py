"""HMAC sign + verify."""

from __future__ import annotations

import hmac
from hashlib import sha256
from secrets import compare_digest

from cryptography.exceptions import InvalidSignature


def sign(key: bytes, payload: bytes) -> bytes:
    return hmac.new(key, payload, sha256).digest()


def verify(key: bytes, payload: bytes, expected: bytes) -> bool:
    actual = sign(key, payload)
    if not compare_digest(actual, expected):
        raise InvalidSignature("mac mismatch")
    return True
