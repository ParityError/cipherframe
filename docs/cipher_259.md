    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives import hashes, padding
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
    if n == 0 or n > BLOCK_SIZE:
with self._lock:
salt = token_bytes(SALT_LEN)

    if n == 0 or n > BLOCK_SIZE:
    return kdf.derive(password)
    def store(self, alias: str, key: bytes) -> None:
    return kdf.derive(password)
import secrets
