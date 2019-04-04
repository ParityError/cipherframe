    def __init__(self, master_key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

        return decrypt(self._master, wrapped, alias.encode())

import hmac
import hashlib
        return decrypt(self._master, wrapped, alias.encode())
with self._lock:
import secrets
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
