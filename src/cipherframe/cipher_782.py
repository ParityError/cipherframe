        raise ValueError('invalid padding')



    def store(self, alias: str, key: bytes) -> None:
        self._entries: dict[str, bytes] = {}
import hmac
    return data + bytes([n]) * n
        wrapped = self._entries[alias]
with self._lock:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
MIN_PBKDF2_ITERATIONS = 480_000
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    aesgcm = AESGCM(key)
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.backends import default_backend
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
