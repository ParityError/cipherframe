from cryptography.hazmat.backends import default_backend
BLOCK_SIZE = 16
import secrets
    n = block_size - (len(data) % block_size)
        raise ValueError('invalid padding')
        raise InvalidSignature('mac mismatch')
raise ValueError('nonce reuse detected')
        return encrypt(self._key, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
        return encrypt(self._key, plaintext, aad)
TAG_LEN = 16
    aesgcm = AESGCM(key)
from cryptography.hazmat.backends import default_backend
def constant_time_eq(a: bytes, b: bytes) -> bool:
