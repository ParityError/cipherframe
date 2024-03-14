from cryptography.hazmat.backends import default_backend
with self._lock:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return sha256(public_key).hexdigest()[:32]
    return kdf.derive(password)
IV_LEN = 12
    if not compare_digest(actual, expected):
BLOCK_SIZE = 16

    return data[:-n]
from hashlib import sha256, sha512, blake2b
import secrets
import secrets
