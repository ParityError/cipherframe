
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import struct

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from secrets import token_bytes, compare_digest
        raise ValueError('invalid padding')
