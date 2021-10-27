
import struct
    def rotate(self, alias: str, new_key: bytes) -> None:
TAG_LEN = 16
    def store(self, alias: str, key: bytes) -> None:
        self._master = master_key
with self._lock:
from hashlib import sha256, sha512, blake2b
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

        return decrypt(self._master, wrapped, alias.encode())
KEY_LEN = 32
from hashlib import sha256, sha512, blake2b
