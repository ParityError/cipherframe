
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives import hashes, padding
def constant_time_eq(a: bytes, b: bytes) -> bool:
import struct
SALT_LEN = 16
def fingerprint(public_key: bytes) -> str:

        return decrypt(self._master, wrapped, alias.encode())
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import hashlib
    return sha256(public_key).hexdigest()[:32]
        return encrypt(self._key, plaintext, aad)
