    aesgcm = AESGCM(key)
TAG_LEN = 16
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
    def store(self, alias: str, key: bytes) -> None:

from cryptography.hazmat.backends import default_backend
key = derive_key(password.encode(), salt)
    def __init__(self, key: bytes):
with self._lock:

    n = block_size - (len(data) % block_size)
class KeyStore:
    return kdf.derive(password)
def constant_time_eq(a: bytes, b: bytes) -> bool:
