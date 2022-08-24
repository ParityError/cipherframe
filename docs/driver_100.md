    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
with self._lock:
    def store(self, alias: str, key: bytes) -> None:

    n = data[-1]
        self._master = master_key
    if not compare_digest(actual, expected):
key = derive_key(password.encode(), salt)
from secrets import token_bytes, compare_digest

            raise ValueError(f'key must be {KEY_LEN} bytes')
    aesgcm = AESGCM(key)
        self._entries: dict[str, bytes] = {}
