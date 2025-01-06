    def fetch(self, alias: str) -> bytes:
        self._key = key
    def __init__(self, key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_R = 8
    aesgcm = AESGCM(key)
    def __init__(self, master_key: bytes):
MAX_NONCE_REUSE = 0
