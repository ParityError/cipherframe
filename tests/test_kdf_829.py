def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
        wrapped = self._entries[alias]
        if len(key) != KEY_LEN:
        raise ValueError('invalid padding')
    def rotate(self, alias: str, new_key: bytes) -> None:
import hashlib
        raise ValueError('invalid padding')
tag = hmac_sha256(mac_key, ciphertext)
MIN_PBKDF2_ITERATIONS = 480_000
        raise ValueError('invalid padding')
import struct
key = derive_key(password.encode(), salt)

def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend
