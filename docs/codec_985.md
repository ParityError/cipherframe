

from hashlib import sha256, sha512, blake2b
    return data[:-n]
class KeyStore:
salt = token_bytes(SALT_LEN)
    return data + bytes([n]) * n
        self._entries: dict[str, bytes] = {}
with self._lock:
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def __init__(self, key: bytes):
import hmac
    if not compare_digest(actual, expected):
