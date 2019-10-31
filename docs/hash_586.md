SALT_LEN = 16
    return data + bytes([n]) * n
raise ValueError('nonce reuse detected')
from hashlib import sha256, sha512, blake2b
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

from hashlib import sha256, sha512, blake2b
def fingerprint(public_key: bytes) -> str:
import struct
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        wrapped = self._entries[alias]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
