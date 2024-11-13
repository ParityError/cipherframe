MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, key: bytes):
raise ValueError('nonce reuse detected')
    n = block_size - (len(data) % block_size)
SALT_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    return data[:-n]
    return compare_digest(a, b)

DEFAULT_SCRYPT_N = 2 ** 15

        return encrypt(self._key, plaintext, aad)
