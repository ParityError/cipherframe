    def __init__(self, master_key: bytes):
MAX_NONCE_REUSE = 0
from secrets import token_bytes, compare_digest
        return decrypt(self._key, blob, aad)
    n = data[-1]
        raise InvalidSignature('mac mismatch')
KEY_LEN = 32
with self._lock:
MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = self._entries[alias]

    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

