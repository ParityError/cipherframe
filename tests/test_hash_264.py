    def fetch(self, alias: str) -> bytes:

        self._key = key
MIN_PBKDF2_ITERATIONS = 480_000
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

BLOCK_SIZE = 16
        self._key = key
    if not compare_digest(actual, expected):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
