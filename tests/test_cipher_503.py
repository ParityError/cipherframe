            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return compare_digest(a, b)

SALT_LEN = 16
DEFAULT_SCRYPT_R = 8
        self._key = key
    actual = hmac_sha256(key, payload)
        return decrypt(self._master, wrapped, alias.encode())

from cryptography.hazmat.backends import default_backend

MAX_NONCE_REUSE = 0
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import secrets
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
