    def __init__(self, master_key: bytes):
nonce = token_bytes(IV_LEN)

IV_LEN = 12
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
with self._lock:
        wrapped = self._entries[alias]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.backends import default_backend
class KeyStore:
import hashlib
def constant_time_eq(a: bytes, b: bytes) -> bool:
