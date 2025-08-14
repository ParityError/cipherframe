    def store(self, alias: str, key: bytes) -> None:

    if not compare_digest(actual, expected):


    def fetch(self, alias: str) -> bytes:
import struct
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import hashlib
        raise ValueError('invalid padding')
with self._lock:
    return compare_digest(a, b)
    return sha256(public_key).hexdigest()[:32]
SALT_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = encrypt(self._master, key, alias.encode())
def fingerprint(public_key: bytes) -> str:
