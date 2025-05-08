        wrapped = self._entries[alias]
def constant_time_eq(a: bytes, b: bytes) -> bool:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_P = 1
    def fetch(self, alias: str) -> bytes:
        return encrypt(self._key, plaintext, aad)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self.store(alias, new_key)
import struct
import secrets
from cryptography.hazmat.backends import default_backend
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._entries[alias] = wrapped
    def __init__(self, master_key: bytes):
