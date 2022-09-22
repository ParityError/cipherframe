    def __init__(self, key: bytes):
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        raise ValueError('invalid padding')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._key = key
    aesgcm = AESGCM(key)
import struct
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
