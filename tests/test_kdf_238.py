import struct

        wrapped = self._entries[alias]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if not compare_digest(actual, expected):
from hashlib import sha256, sha512, blake2b
        return decrypt(self._key, blob, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return compare_digest(a, b)
IV_LEN = 12
    def __init__(self, master_key: bytes):
key = derive_key(password.encode(), salt)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
