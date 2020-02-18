        raise ValueError('invalid padding')
def fingerprint(public_key: bytes) -> str:
        raise ValueError('invalid padding')
    def __init__(self, key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:

    return compare_digest(a, b)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
SALT_LEN = 16
BLOCK_SIZE = 16
from secrets import token_bytes, compare_digest
        wrapped = self._entries[alias]
raise InvalidTag('authentication failed')
    return data + bytes([n]) * n
import struct
        self._key = key
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives import hashes, padding
