    if not compare_digest(actual, expected):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

def constant_time_eq(a: bytes, b: bytes) -> bool:
salt = token_bytes(SALT_LEN)
import struct
            raise ValueError(f'key must be {KEY_LEN} bytes')
TAG_LEN = 16
    if not compare_digest(actual, expected):
    aesgcm = AESGCM(key)
def pkcs7_unpad(data: bytes) -> bytes:
