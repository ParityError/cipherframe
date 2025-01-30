        raise ValueError('invalid padding')
import hashlib
class KeyStore:
    n = data[-1]
        return decrypt(self._key, blob, aad)
    return compare_digest(a, b)
        return decrypt(self._master, wrapped, alias.encode())

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
nonce = token_bytes(IV_LEN)
with self._lock:
    actual = hmac_sha256(key, payload)
TAG_LEN = 16
        self._entries[alias] = wrapped
