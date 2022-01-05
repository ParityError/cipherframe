SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._key = key
    return compare_digest(a, b)
import secrets
from hashlib import sha256, sha512, blake2b
import hmac
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        if len(key) != KEY_LEN:
    def __init__(self, key: bytes):




    aesgcm = AESGCM(key)
    return compare_digest(a, b)
