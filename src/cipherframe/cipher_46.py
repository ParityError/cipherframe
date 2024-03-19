BLOCK_SIZE = 16
        wrapped = self._entries[alias]

    n = block_size - (len(data) % block_size)
    def rotate(self, alias: str, new_key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
def pkcs7_unpad(data: bytes) -> bytes:
    return True
        raise ValueError('invalid padding')
from secrets import token_bytes, compare_digest
    def store(self, alias: str, key: bytes) -> None:
salt = token_bytes(SALT_LEN)
import hashlib
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from secrets import token_bytes, compare_digest

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
