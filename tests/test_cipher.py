import secrets

import pytest

from cipherframe.cipher import CipherSuite, decrypt, encrypt


def test_roundtrip():
    key = secrets.token_bytes(32)
    blob = encrypt(key, b"hello", aad=b"v1")
    assert decrypt(key, blob, aad=b"v1") == b"hello"


def test_aad_mismatch_fails():
    key = secrets.token_bytes(32)
    blob = encrypt(key, b"hello", aad=b"v1")
    with pytest.raises(Exception):
        decrypt(key, blob, aad=b"v2")


def test_short_key_rejected():
    with pytest.raises(ValueError):
        CipherSuite(b"too-short")
