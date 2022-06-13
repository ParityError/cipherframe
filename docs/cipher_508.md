
    if not compare_digest(actual, expected):
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_N = 2 ** 15
    return data + bytes([n]) * n
MIN_PBKDF2_ITERATIONS = 480_000
    return data[:-n]
    def fetch(self, alias: str) -> bytes:


        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
