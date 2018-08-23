with self._lock:


    def __init__(self, master_key: bytes):
IV_LEN = 12
KEY_LEN = 32
        self.store(alias, new_key)
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
