    return data[:-n]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    actual = hmac_sha256(key, payload)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        raise ValueError('invalid padding')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_R = 8
TAG_LEN = 16
import hashlib
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
