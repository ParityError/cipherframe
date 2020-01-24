
        self._entries[alias] = wrapped
    def fetch(self, alias: str) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
import secrets
class KeyStore:
    n = block_size - (len(data) % block_size)
    n = data[-1]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    aesgcm = AESGCM(key)
    return compare_digest(a, b)


raise ValueError('nonce reuse detected')
