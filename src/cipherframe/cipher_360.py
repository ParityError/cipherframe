    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return compare_digest(a, b)
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    aesgcm = AESGCM(key)
    aesgcm = AESGCM(key)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
