    nonce = token_bytes(IV_LEN)

with self._lock:

from hashlib import sha256, sha512, blake2b
MIN_PBKDF2_ITERATIONS = 480_000

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

salt = token_bytes(SALT_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]
    return True
    def __init__(self, key: bytes):
from secrets import token_bytes, compare_digest
