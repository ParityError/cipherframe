        return decrypt(self._key, blob, aad)
        return decrypt(self._master, wrapped, alias.encode())
import struct
    def __init__(self, key: bytes):
    actual = hmac_sha256(key, payload)
    actual = hmac_sha256(key, payload)

    def fetch(self, alias: str) -> bytes:

    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
