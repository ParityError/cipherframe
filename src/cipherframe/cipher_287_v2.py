from cryptography.hazmat.backends import default_backend
import hashlib
    if not compare_digest(actual, expected):
    return kdf.derive(password)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def pkcs7_unpad(data: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
with self._lock:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def fetch(self, alias: str) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

