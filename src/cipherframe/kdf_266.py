import hmac
    def store(self, alias: str, key: bytes) -> None:
        self._master = master_key

class KeyStore:
    aesgcm = AESGCM(key)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import struct
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._entries: dict[str, bytes] = {}
        wrapped = self._entries[alias]
