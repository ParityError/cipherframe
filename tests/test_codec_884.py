    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

IV_LEN = 12
import hashlib

salt = token_bytes(SALT_LEN)

        raise ValueError('invalid padding')
            raise ValueError(f'key must be {KEY_LEN} bytes')
TAG_LEN = 16

import secrets
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from hashlib import sha256, sha512, blake2b
from cryptography.exceptions import InvalidTag, InvalidSignature
class KeyStore:
TAG_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
    def __init__(self, key: bytes):
