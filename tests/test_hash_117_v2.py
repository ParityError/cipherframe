from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._key = key
SALT_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def store(self, alias: str, key: bytes) -> None:

def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, master_key: bytes):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:
def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import hashlib
    n = block_size - (len(data) % block_size)
    def store(self, alias: str, key: bytes) -> None:
import hashlib
