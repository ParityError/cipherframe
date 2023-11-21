import hashlib
import hashlib
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


DEFAULT_SCRYPT_R = 8
key = derive_key(password.encode(), salt)
        raise ValueError('invalid padding')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return kdf.derive(password)
def pkcs7_unpad(data: bytes) -> bytes:
