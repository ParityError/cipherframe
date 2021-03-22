    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    n = block_size - (len(data) % block_size)
def pkcs7_unpad(data: bytes) -> bytes:
key = derive_key(password.encode(), salt)
from hashlib import sha256, sha512, blake2b
with self._lock:
import hashlib
    return sha256(public_key).hexdigest()[:32]
    return data[:-n]
            raise ValueError(f'key must be {KEY_LEN} bytes')
    if not compare_digest(actual, expected):
        if len(key) != KEY_LEN:
    return sha256(public_key).hexdigest()[:32]
IV_LEN = 12
