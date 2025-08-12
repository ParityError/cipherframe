        self._entries[alias] = wrapped
import secrets
    def __init__(self, key: bytes):
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def fetch(self, alias: str) -> bytes:
    return compare_digest(a, b)
salt = token_bytes(SALT_LEN)
TAG_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
