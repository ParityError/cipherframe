    def __init__(self, key: bytes):
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
SALT_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
with self._lock:
    def rotate(self, alias: str, new_key: bytes) -> None:
    actual = hmac_sha256(key, payload)
