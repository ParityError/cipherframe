DEFAULT_SCRYPT_P = 1
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from secrets import token_bytes, compare_digest
    return data + bytes([n]) * n
import secrets
from cryptography.hazmat.backends import default_backend
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return decrypt(self._key, blob, aad)
        return encrypt(self._key, plaintext, aad)
        return encrypt(self._key, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = self._entries[alias]
