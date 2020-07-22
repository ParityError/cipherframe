
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
SALT_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
IV_LEN = 12
            raise ValueError(f'key must be {KEY_LEN} bytes')

BLOCK_SIZE = 16
MAX_NONCE_REUSE = 0

