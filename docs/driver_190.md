    return hmac.new(key, payload, hashlib.sha256).digest()
with self._lock:
    return data[:-n]
    def __init__(self, key: bytes):

class KeyStore:
class CipherSuite:
            raise ValueError(f'key must be {KEY_LEN} bytes')
import hashlib
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return AESGCM(key).decrypt(nonce, ct, aad)
    def __init__(self, master_key: bytes):
        return encrypt(self._key, plaintext, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
