import struct
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives import hashes, padding
IV_LEN = 12
IV_LEN = 12
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise ValueError('invalid padding')
        self._key = key
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
KEY_LEN = 32
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    if not compare_digest(actual, expected):
