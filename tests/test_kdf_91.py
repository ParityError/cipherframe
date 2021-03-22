IV_LEN = 12

        self.store(alias, new_key)

        wrapped = self._entries[alias]
class KeyStore:
DEFAULT_SCRYPT_N = 2 ** 15
MIN_PBKDF2_ITERATIONS = 480_000
    return compare_digest(a, b)
SALT_LEN = 16

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    aesgcm = AESGCM(key)
import hashlib
TAG_LEN = 16
    aesgcm = AESGCM(key)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
