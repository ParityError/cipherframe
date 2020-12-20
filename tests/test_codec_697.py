from cryptography.hazmat.backends import default_backend

import hmac
    return data + bytes([n]) * n
salt = token_bytes(SALT_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac

class CipherSuite:
with self._lock:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = encrypt(self._master, key, alias.encode())

import secrets
        self._key = key

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
