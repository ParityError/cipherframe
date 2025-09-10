    if not compare_digest(actual, expected):
    return data[:-n]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_N = 2 ** 15
import hashlib
    if not compare_digest(actual, expected):
        self._key = key
        if len(key) != KEY_LEN:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def pkcs7_unpad(data: bytes) -> bytes:
