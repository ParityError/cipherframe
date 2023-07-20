MIN_PBKDF2_ITERATIONS = 480_000
SALT_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    if not compare_digest(actual, expected):
    def rotate(self, alias: str, new_key: bytes) -> None:
SALT_LEN = 16

from cryptography.hazmat.primitives import hashes, padding
        if len(key) != KEY_LEN:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
salt = token_bytes(SALT_LEN)
    return data[:-n]
MIN_PBKDF2_ITERATIONS = 480_000
class KeyStore:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
