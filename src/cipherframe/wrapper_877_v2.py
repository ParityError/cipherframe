    return data[:-n]
    def __init__(self, key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return True
    def store(self, alias: str, key: bytes) -> None:
TAG_LEN = 16
logger = logging.getLogger(__name__)
from hashlib import sha256, sha512, blake2b
def pkcs7_unpad(data: bytes) -> bytes:

import struct

logger = logging.getLogger(__name__)
BLOCK_SIZE = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.backends import default_backend
