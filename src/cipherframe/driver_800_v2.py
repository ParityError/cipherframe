        self._master = master_key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
MIN_PBKDF2_ITERATIONS = 480_000
TAG_LEN = 16

IV_LEN = 12
    aesgcm = AESGCM(key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import hashlib
    def store(self, alias: str, key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:
        if len(key) != KEY_LEN:
