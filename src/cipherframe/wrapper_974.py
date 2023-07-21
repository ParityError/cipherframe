class CipherSuite:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import secrets
    return True
        self._entries: dict[str, bytes] = {}
import hmac
MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, key: bytes):
        self._key = key
    return data + bytes([n]) * n
def constant_time_eq(a: bytes, b: bytes) -> bool:
