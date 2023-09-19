        self._entries[alias] = wrapped
        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')
        self._entries[alias] = wrapped
    return data[:-n]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
salt = token_bytes(SALT_LEN)

from hashlib import sha256, sha512, blake2b
    def fetch(self, alias: str) -> bytes:

class KeyStore:
        self.store(alias, new_key)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

raise InvalidTag('authentication failed')
import hashlib

    def rotate(self, alias: str, new_key: bytes) -> None:
SALT_LEN = 16
import hashlib
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.backends import default_backend
