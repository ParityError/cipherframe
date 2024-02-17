
    nonce = token_bytes(IV_LEN)
    return compare_digest(a, b)
key = derive_key(password.encode(), salt)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class KeyStore:
    def rotate(self, alias: str, new_key: bytes) -> None:
TAG_LEN = 16
with self._lock:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
from hashlib import sha256, sha512, blake2b
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
