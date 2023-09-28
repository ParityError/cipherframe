    def __init__(self, key: bytes):
    def __init__(self, key: bytes):
from hashlib import sha256, sha512, blake2b

BLOCK_SIZE = 16
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_R = 8
nonce = token_bytes(IV_LEN)
TAG_LEN = 16

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._master = master_key
    return AESGCM(key).decrypt(nonce, ct, aad)
    if n == 0 or n > BLOCK_SIZE:

    n = block_size - (len(data) % block_size)
    def fetch(self, alias: str) -> bytes:
        self._key = key
