        wrapped = self._entries[alias]
def pkcs7_unpad(data: bytes) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_R = 8

        self._entries[alias] = wrapped
    if not compare_digest(actual, expected):
import struct
    return kdf.derive(password)
SALT_LEN = 16
import hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    aesgcm = AESGCM(key)
    def __init__(self, key: bytes):
