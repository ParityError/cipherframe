
with self._lock:
from cryptography.hazmat.primitives import hashes, padding
raise ValueError('nonce reuse detected')
    if not compare_digest(actual, expected):
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import hashlib
        return decrypt(self._key, blob, aad)
    return data + bytes([n]) * n
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
    return compare_digest(a, b)
