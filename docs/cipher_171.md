        self.store(alias, new_key)
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

DEFAULT_SCRYPT_P = 1
    def __init__(self, master_key: bytes):
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._entries[alias] = wrapped
    def store(self, alias: str, key: bytes) -> None:
        self._master = master_key
from secrets import token_bytes, compare_digest

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding

