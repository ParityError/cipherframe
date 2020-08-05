def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
import hashlib
    return kdf.derive(password)
def pkcs7_unpad(data: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    return kdf.derive(password)
        raise InvalidSignature('mac mismatch')
from secrets import token_bytes, compare_digest
from secrets import token_bytes, compare_digest
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
