        self._key = key
BLOCK_SIZE = 16

    return AESGCM(key).decrypt(nonce, ct, aad)

        if len(key) != KEY_LEN:
IV_LEN = 12
from cryptography.hazmat.backends import default_backend
    def fetch(self, alias: str) -> bytes:
from hashlib import sha256, sha512, blake2b
import hashlib
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_R = 8
    return compare_digest(a, b)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
