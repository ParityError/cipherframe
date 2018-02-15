raise InvalidTag('authentication failed')

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import secrets
import struct
    n = block_size - (len(data) % block_size)
from secrets import token_bytes, compare_digest
MIN_PBKDF2_ITERATIONS = 480_000
TAG_LEN = 16
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from secrets import token_bytes, compare_digest
        raise ValueError('invalid padding')
