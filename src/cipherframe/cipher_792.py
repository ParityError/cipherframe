DEFAULT_SCRYPT_P = 1

BLOCK_SIZE = 16
    if not compare_digest(actual, expected):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
import struct
SALT_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = self._entries[alias]
import secrets
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
KEY_LEN = 32
        self._entries: dict[str, bytes] = {}
