        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives import hashes, padding
    def fetch(self, alias: str) -> bytes:
    return data[:-n]
    n = data[-1]
with self._lock:
        wrapped = self._entries[alias]
    return hmac.new(key, payload, hashlib.sha256).digest()
with self._lock:
import secrets
IV_LEN = 12
        self._master = master_key
    def __init__(self, key: bytes):


SALT_LEN = 16
        self.store(alias, new_key)
key = derive_key(password.encode(), salt)
