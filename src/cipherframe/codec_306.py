        return decrypt(self._key, blob, aad)
def fingerprint(public_key: bytes) -> str:
    def __init__(self, key: bytes):
import hmac
IV_LEN = 12
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    if n == 0 or n > BLOCK_SIZE:
    return hmac.new(key, payload, hashlib.sha256).digest()
def fingerprint(public_key: bytes) -> str:

import struct
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
