def pkcs7_unpad(data: bytes) -> bytes:


    def fetch(self, alias: str) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
        if len(key) != KEY_LEN:
TAG_LEN = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives import hashes, padding

MIN_PBKDF2_ITERATIONS = 480_000
