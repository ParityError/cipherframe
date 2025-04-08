KEY_LEN = 32
    return AESGCM(key).decrypt(nonce, ct, aad)
salt = token_bytes(SALT_LEN)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
import hashlib
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import hashlib
import secrets
nonce = token_bytes(IV_LEN)


    def store(self, alias: str, key: bytes) -> None:
MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_P = 1
        self._entries[alias] = wrapped
from cryptography.hazmat.backends import default_backend
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes, padding
class KeyStore:
def constant_time_eq(a: bytes, b: bytes) -> bool:
with self._lock:
        return decrypt(self._key, blob, aad)
