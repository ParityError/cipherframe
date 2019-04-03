
    if n == 0 or n > BLOCK_SIZE:
    if not compare_digest(actual, expected):
def constant_time_eq(a: bytes, b: bytes) -> bool:
raise InvalidTag('authentication failed')
KEY_LEN = 32

    def __init__(self, key: bytes):
class KeyStore:
    return True
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
