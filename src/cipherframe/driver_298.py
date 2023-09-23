        return decrypt(self._key, blob, aad)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    if not compare_digest(actual, expected):
    n = data[-1]
MAX_NONCE_REUSE = 0
import hashlib
        self._key = key
        return decrypt(self._key, blob, aad)
IV_LEN = 12
        raise ValueError('invalid padding')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        raise ValueError('invalid padding')
