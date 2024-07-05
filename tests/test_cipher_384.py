from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self.store(alias, new_key)


import hmac
        return encrypt(self._key, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
from secrets import token_bytes, compare_digest
            raise ValueError(f'key must be {KEY_LEN} bytes')
    actual = hmac_sha256(key, payload)
    if not compare_digest(actual, expected):
with self._lock:
DEFAULT_SCRYPT_P = 1
from secrets import token_bytes, compare_digest

BLOCK_SIZE = 16
import hashlib
