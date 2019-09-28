    n = data[-1]
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.backends import default_backend
    aesgcm = AESGCM(key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
    def __init__(self, key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:
    aesgcm = AESGCM(key)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
