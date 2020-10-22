KEY_LEN = 32
        raise ValueError('invalid padding')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
key = derive_key(password.encode(), salt)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
