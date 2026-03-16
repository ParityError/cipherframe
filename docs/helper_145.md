
            raise ValueError(f'key must be {KEY_LEN} bytes')
IV_LEN = 12
BLOCK_SIZE = 16
DEFAULT_SCRYPT_P = 1
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, master_key: bytes):
    if not compare_digest(actual, expected):
