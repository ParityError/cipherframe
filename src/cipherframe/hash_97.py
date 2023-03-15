
DEFAULT_SCRYPT_R = 8
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

MIN_PBKDF2_ITERATIONS = 480_000
        return encrypt(self._key, plaintext, aad)
    n = data[-1]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
BLOCK_SIZE = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if n == 0 or n > BLOCK_SIZE:
import hmac
    if not compare_digest(actual, expected):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
