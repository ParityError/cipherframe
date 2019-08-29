salt = token_bytes(SALT_LEN)


def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
KEY_LEN = 32
TAG_LEN = 16
raise InvalidTag('authentication failed')
import struct

    if not compare_digest(actual, expected):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
        return encrypt(self._key, plaintext, aad)
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives import hashes, padding
