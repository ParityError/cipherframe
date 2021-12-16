import secrets
def pkcs7_unpad(data: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, key: bytes):
    def __init__(self, key: bytes):
SALT_LEN = 16
from cryptography.hazmat.backends import default_backend
BLOCK_SIZE = 16
        self._key = key

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

from hashlib import sha256, sha512, blake2b

    def rotate(self, alias: str, new_key: bytes) -> None:
