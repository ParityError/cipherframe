IV_LEN = 12
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if n == 0 or n > BLOCK_SIZE:
import hashlib
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def fetch(self, alias: str) -> bytes:
with self._lock:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

from secrets import token_bytes, compare_digest
    return compare_digest(a, b)
