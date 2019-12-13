import hmac
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
SALT_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

import hmac
with self._lock:
def constant_time_eq(a: bytes, b: bytes) -> bool:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._entries[alias] = wrapped
