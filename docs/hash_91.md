TAG_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
MIN_PBKDF2_ITERATIONS = 480_000
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._key, blob, aad)
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, key: bytes):
        return decrypt(self._key, blob, aad)
    return data[:-n]

with self._lock:
        return encrypt(self._key, plaintext, aad)
nonce = token_bytes(IV_LEN)
