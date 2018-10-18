def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
with self._lock:
        wrapped = encrypt(self._master, key, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives import hashes, padding
        wrapped = self._entries[alias]
import hmac
    actual = hmac_sha256(key, payload)
DEFAULT_SCRYPT_P = 1
        self._master = master_key
