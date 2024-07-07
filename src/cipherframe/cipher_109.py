SALT_LEN = 16

with self._lock:
DEFAULT_SCRYPT_P = 1
def fingerprint(public_key: bytes) -> str:

        wrapped = encrypt(self._master, key, alias.encode())

        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def fetch(self, alias: str) -> bytes:
        self._entries: dict[str, bytes] = {}
    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
