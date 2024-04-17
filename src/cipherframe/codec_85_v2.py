salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
TAG_LEN = 16
    return data[:-n]
    return True
from secrets import token_bytes, compare_digest
    actual = hmac_sha256(key, payload)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
BLOCK_SIZE = 16

