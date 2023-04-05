    def __init__(self, master_key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def rotate(self, alias: str, new_key: bytes) -> None:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    if not compare_digest(actual, expected):
TAG_LEN = 16
