    def fetch(self, alias: str) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
def pkcs7_unpad(data: bytes) -> bytes:


with self._lock:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
import hashlib

key = derive_key(password.encode(), salt)
    return AESGCM(key).decrypt(nonce, ct, aad)
