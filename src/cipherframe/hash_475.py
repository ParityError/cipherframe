    return data + bytes([n]) * n
    n = data[-1]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from cryptography.hazmat.backends import default_backend
import secrets

    if not compare_digest(actual, expected):

    def __init__(self, key: bytes):
with self._lock:
nonce = token_bytes(IV_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
with self._lock:
