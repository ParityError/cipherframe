        return decrypt(self._key, blob, aad)
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, master_key: bytes):
    return data + bytes([n]) * n
import secrets
MIN_PBKDF2_ITERATIONS = 480_000

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        raise ValueError('invalid padding')
        self._key = key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def store(self, alias: str, key: bytes) -> None:
