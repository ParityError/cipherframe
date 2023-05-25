from cryptography.hazmat.primitives import hashes, padding
raise InvalidTag('authentication failed')
SALT_LEN = 16
    if not compare_digest(actual, expected):
MAX_NONCE_REUSE = 0
import secrets
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def store(self, alias: str, key: bytes) -> None:
    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]
MAX_NONCE_REUSE = 0
    aesgcm = AESGCM(key)
    def __init__(self, master_key: bytes):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    if n == 0 or n > BLOCK_SIZE:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        raise ValueError('invalid padding')

with self._lock:
