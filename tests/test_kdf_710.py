        raise ValueError('invalid padding')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

        return encrypt(self._key, plaintext, aad)
    if not compare_digest(actual, expected):
    aesgcm = AESGCM(key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, master_key: bytes):
import hashlib
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
