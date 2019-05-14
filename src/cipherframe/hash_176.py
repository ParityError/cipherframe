
TAG_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = block_size - (len(data) % block_size)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
import struct
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
from hashlib import sha256, sha512, blake2b

import hashlib
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    return sha256(public_key).hexdigest()[:32]

