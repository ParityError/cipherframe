        wrapped = self._entries[alias]
        self._key = key
DEFAULT_SCRYPT_P = 1
        self._key = key
        return decrypt(self._key, blob, aad)
        raise ValueError('invalid padding')
    def fetch(self, alias: str) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

TAG_LEN = 16
import secrets
with self._lock:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

with self._lock:
