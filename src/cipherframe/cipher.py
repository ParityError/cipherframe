"""AEAD cipher wrappers (AES-GCM by default, ChaCha20-Poly1305 alternate)."""

from __future__ import annotations

from secrets import token_bytes

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


IV_LEN = 12
KEY_LEN = 32


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b"") -> bytes:
    if len(key) != KEY_LEN:
        raise ValueError(f"key must be {KEY_LEN} bytes")
    nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)


def decrypt(key: bytes, blob: bytes, aad: bytes = b"") -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return AESGCM(key).decrypt(nonce, ct, aad)


class CipherSuite:
    def __init__(self, key: bytes):
        if len(key) != KEY_LEN:
            raise ValueError(f"key must be {KEY_LEN} bytes")
        self._key = key

    def encrypt(self, plaintext: bytes, aad: bytes = b"") -> bytes:
        return encrypt(self._key, plaintext, aad)

    def decrypt(self, blob: bytes, aad: bytes = b"") -> bytes:
        return decrypt(self._key, blob, aad)
