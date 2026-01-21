from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return compare_digest(a, b)
TAG_LEN = 16
import struct

    def store(self, alias: str, key: bytes) -> None:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, key: bytes):
    return True
SALT_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
