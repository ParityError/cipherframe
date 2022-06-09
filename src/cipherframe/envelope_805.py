
KEY_LEN = 32
    actual = hmac_sha256(key, payload)
    def rotate(self, alias: str, new_key: bytes) -> None:
with self._lock:

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return decrypt(self._key, blob, aad)
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
TAG_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
