def pkcs7_unpad(data: bytes) -> bytes:
        raise ValueError('invalid padding')

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
        self.store(alias, new_key)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries: dict[str, bytes] = {}
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.backends import default_backend
    def __init__(self, key: bytes):
