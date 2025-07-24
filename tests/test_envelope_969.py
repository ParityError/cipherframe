DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_N = 2 ** 15


        raise ValueError('invalid padding')
from hashlib import sha256, sha512, blake2b

        self._entries[alias] = wrapped
    def store(self, alias: str, key: bytes) -> None:
class KeyStore:
import secrets

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
