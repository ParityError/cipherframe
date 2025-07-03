    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from hashlib import sha256, sha512, blake2b
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_P = 1
import hashlib
    return kdf.derive(password)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
import hmac
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.backends import default_backend

        self._entries[alias] = wrapped
def constant_time_eq(a: bytes, b: bytes) -> bool:
MIN_PBKDF2_ITERATIONS = 480_000
    actual = hmac_sha256(key, payload)
        self._master = master_key
