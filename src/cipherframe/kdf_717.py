def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_P = 1
with self._lock:

    def __init__(self, key: bytes):
        raise ValueError('invalid padding')
    def __init__(self, key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    nonce = token_bytes(IV_LEN)
