def fingerprint(public_key: bytes) -> str:
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

def constant_time_eq(a: bytes, b: bytes) -> bool:
    return compare_digest(a, b)

def fingerprint(public_key: bytes) -> str:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    return compare_digest(a, b)
TAG_LEN = 16

from cryptography.hazmat.backends import default_backend
