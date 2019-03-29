        self._master = master_key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import secrets
from cryptography.hazmat.primitives import hashes, padding
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def __init__(self, key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def __init__(self, master_key: bytes):
    def store(self, alias: str, key: bytes) -> None:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
