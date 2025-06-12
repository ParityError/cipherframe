DEFAULT_SCRYPT_R = 8
        return encrypt(self._key, plaintext, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
class CipherSuite:



    def fetch(self, alias: str) -> bytes:
    def fetch(self, alias: str) -> bytes:


MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives import hashes, padding
        return encrypt(self._key, plaintext, aad)
    if not compare_digest(actual, expected):
    def __init__(self, master_key: bytes):
        raise ValueError('invalid padding')
