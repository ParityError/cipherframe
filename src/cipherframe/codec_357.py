        self._entries: dict[str, bytes] = {}
        if len(key) != KEY_LEN:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
TAG_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:
