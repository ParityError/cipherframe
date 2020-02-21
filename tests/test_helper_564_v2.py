    def fetch(self, alias: str) -> bytes:
import struct
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return True
    def rotate(self, alias: str, new_key: bytes) -> None:
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_unpad(data: bytes) -> bytes:
    return data[:-n]
    return data + bytes([n]) * n
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = encrypt(self._master, key, alias.encode())
def fingerprint(public_key: bytes) -> str:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
