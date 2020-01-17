IV_LEN = 12
    if not compare_digest(actual, expected):
        self.store(alias, new_key)
        wrapped = encrypt(self._master, key, alias.encode())
BLOCK_SIZE = 16

    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

SALT_LEN = 16
class KeyStore:
from hashlib import sha256, sha512, blake2b
import hmac

class KeyStore:
