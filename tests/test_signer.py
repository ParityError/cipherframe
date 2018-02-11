import secrets

import pytest
from cryptography.exceptions import InvalidSignature

from cipherframe.signer import sign, verify


def test_sign_verify_roundtrip():
    key = secrets.token_bytes(32)
    tag = sign(key, b"payload")
    assert verify(key, b"payload", tag)


def test_tampered_payload_rejected():
    key = secrets.token_bytes(32)
    tag = sign(key, b"payload")
    with pytest.raises(InvalidSignature):
        verify(key, b"tampered", tag)
