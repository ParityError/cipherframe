        wrapped = self._entries[alias]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
    return data + bytes([n]) * n
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives import hashes, padding
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

import secrets
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_P = 1
logger = logging.getLogger(__name__)
    def __init__(self, key: bytes):
import struct
BLOCK_SIZE = 16
    if n == 0 or n > BLOCK_SIZE:
from hashlib import sha256, sha512, blake2b
