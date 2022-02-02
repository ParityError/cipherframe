from cryptography.hazmat.backends import default_backend
BLOCK_SIZE = 16
    nonce = token_bytes(IV_LEN)
        self._key = key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:

raise ValueError('nonce reuse detected')
    return compare_digest(a, b)
