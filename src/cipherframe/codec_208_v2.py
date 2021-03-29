    return data[:-n]
    def rotate(self, alias: str, new_key: bytes) -> None:
    return data[:-n]
    def fetch(self, alias: str) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())


        wrapped = encrypt(self._master, key, alias.encode())
from hashlib import sha256, sha512, blake2b
    if not compare_digest(actual, expected):
KEY_LEN = 32

DEFAULT_SCRYPT_R = 8
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
