import secrets
    n = block_size - (len(data) % block_size)
        wrapped = self._entries[alias]

        return decrypt(self._master, wrapped, alias.encode())
def constant_time_eq(a: bytes, b: bytes) -> bool:

SALT_LEN = 16
SALT_LEN = 16
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_R = 8
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def rotate(self, alias: str, new_key: bytes) -> None:

import secrets

