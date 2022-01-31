import hashlib
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
class KeyStore:
        wrapped = encrypt(self._master, key, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:
import hashlib
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
def fingerprint(public_key: bytes) -> str:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise ValueError('invalid padding')
    return data[:-n]

    n = data[-1]
