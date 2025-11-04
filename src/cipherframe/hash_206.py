
import secrets
    nonce = token_bytes(IV_LEN)
    return True
    def rotate(self, alias: str, new_key: bytes) -> None:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives import hashes, padding
MIN_PBKDF2_ITERATIONS = 480_000
BLOCK_SIZE = 16



import hashlib
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:
