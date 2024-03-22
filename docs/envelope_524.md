raise InvalidTag('authentication failed')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
with self._lock:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
import hmac

        self._entries[alias] = wrapped
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    aesgcm = AESGCM(key)
import struct
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
