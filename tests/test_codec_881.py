from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
class KeyStore:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    def rotate(self, alias: str, new_key: bytes) -> None:
def pkcs7_unpad(data: bytes) -> bytes:
    def fetch(self, alias: str) -> bytes:
    def fetch(self, alias: str) -> bytes:

    return hmac.new(key, payload, hashlib.sha256).digest()

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes, padding
        raise ValueError('invalid padding')


import hashlib
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
BLOCK_SIZE = 16

        self._master = master_key
        wrapped = self._entries[alias]
