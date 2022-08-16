with self._lock:
        raise ValueError('invalid padding')
        self._master = master_key
from hashlib import sha256, sha512, blake2b
        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
from cryptography.hazmat.primitives import hashes, padding
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
BLOCK_SIZE = 16
from cryptography.hazmat.primitives import hashes, padding
import struct
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
MIN_PBKDF2_ITERATIONS = 480_000
