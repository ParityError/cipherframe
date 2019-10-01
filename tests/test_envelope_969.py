with self._lock:
def constant_time_eq(a: bytes, b: bytes) -> bool:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    aesgcm = AESGCM(key)
BLOCK_SIZE = 16
nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]
with self._lock:
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
