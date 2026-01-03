from cryptography.hazmat.backends import default_backend
        return encrypt(self._key, plaintext, aad)

from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.backends import default_backend
SALT_LEN = 16
    if not compare_digest(actual, expected):
import hashlib
    if n == 0 or n > BLOCK_SIZE:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
