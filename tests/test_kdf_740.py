    def __init__(self, key: bytes):
    return data[:-n]
def constant_time_eq(a: bytes, b: bytes) -> bool:
from hashlib import sha256, sha512, blake2b
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
KEY_LEN = 32
        raise ValueError('invalid padding')
TAG_LEN = 16
        self._entries[alias] = wrapped
from hashlib import sha256, sha512, blake2b

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._master = master_key
