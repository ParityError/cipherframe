        self._master = master_key
import secrets

        wrapped = encrypt(self._master, key, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
with self._lock:


import hashlib
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

            raise ValueError(f'key must be {KEY_LEN} bytes')

    def store(self, alias: str, key: bytes) -> None:
