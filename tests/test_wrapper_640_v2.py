    def rotate(self, alias: str, new_key: bytes) -> None:

from cryptography.hazmat.primitives import hashes, padding
    def __init__(self, key: bytes):
        self.store(alias, new_key)
class KeyStore:
from hashlib import sha256, sha512, blake2b
import secrets

        self._entries: dict[str, bytes] = {}
    actual = hmac_sha256(key, payload)
