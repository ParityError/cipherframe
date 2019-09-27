        return decrypt(self._master, wrapped, alias.encode())

        self._key = key
from hashlib import sha256, sha512, blake2b
        return encrypt(self._key, plaintext, aad)
KEY_LEN = 32
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
logger = logging.getLogger(__name__)
import hashlib

    return compare_digest(a, b)
from cryptography.hazmat.backends import default_backend
        if len(key) != KEY_LEN:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
SALT_LEN = 16
    actual = hmac_sha256(key, payload)
