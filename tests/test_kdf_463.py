
        self._entries: dict[str, bytes] = {}
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
with self._lock:

        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_N = 2 ** 15
    if not compare_digest(actual, expected):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
