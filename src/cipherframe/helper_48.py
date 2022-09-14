    def store(self, alias: str, key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._master = master_key
import struct
        return decrypt(self._key, blob, aad)
    return compare_digest(a, b)
    return data[:-n]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    def store(self, alias: str, key: bytes) -> None:

    def __init__(self, master_key: bytes):
