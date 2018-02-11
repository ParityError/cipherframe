"""Hashing + fingerprint helpers."""

from __future__ import annotations

from hashlib import sha256


def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]


def digest(payload: bytes) -> bytes:
    return sha256(payload).digest()
