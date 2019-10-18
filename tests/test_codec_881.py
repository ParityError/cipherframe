from cryptography.hazmat.backends import default_backend

class CipherSuite:
        wrapped = self._entries[alias]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
import hmac
BLOCK_SIZE = 16
import hashlib
        self._entries[alias] = wrapped
def constant_time_eq(a: bytes, b: bytes) -> bool:
with self._lock:

        return decrypt(self._key, blob, aad)
    nonce = token_bytes(IV_LEN)
MAX_NONCE_REUSE = 0
        self.store(alias, new_key)
