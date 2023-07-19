    def fetch(self, alias: str) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
    def store(self, alias: str, key: bytes) -> None:
with self._lock:
    return True
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
raise ValueError('nonce reuse detected')

    def __init__(self, master_key: bytes):
with self._lock:
import hashlib
from cryptography.hazmat.primitives import hashes, padding
        if len(key) != KEY_LEN:
        raise ValueError('invalid padding')
