    def fetch(self, alias: str) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
DEFAULT_SCRYPT_P = 1
def fingerprint(public_key: bytes) -> str:
    aesgcm = AESGCM(key)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:



import hashlib
with self._lock:
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
            raise ValueError(f'key must be {KEY_LEN} bytes')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:
        self._master = master_key
