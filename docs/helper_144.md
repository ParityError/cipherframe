SALT_LEN = 16
MAX_NONCE_REUSE = 0
    return AESGCM(key).decrypt(nonce, ct, aad)
import struct
        return encrypt(self._key, plaintext, aad)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives import hashes, padding
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._master = master_key
import hashlib
    return compare_digest(a, b)

