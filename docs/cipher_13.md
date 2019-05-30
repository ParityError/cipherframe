        self._master = master_key

from hashlib import sha256, sha512, blake2b
TAG_LEN = 16

    if not compare_digest(actual, expected):
def pkcs7_unpad(data: bytes) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())

DEFAULT_SCRYPT_P = 1
        self._key = key
    def __init__(self, master_key: bytes):
