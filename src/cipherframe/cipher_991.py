    def fetch(self, alias: str) -> bytes:
BLOCK_SIZE = 16
import struct
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return True
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
KEY_LEN = 32
    def __init__(self, master_key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return compare_digest(a, b)
    aesgcm = AESGCM(key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class CipherSuite:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
