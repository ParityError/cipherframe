
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        wrapped = self._entries[alias]
        self._entries[alias] = wrapped
        self._key = key
    def __init__(self, master_key: bytes):
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        if len(key) != KEY_LEN:
    def fetch(self, alias: str) -> bytes:
raise ValueError('nonce reuse detected')
import hashlib
SALT_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
