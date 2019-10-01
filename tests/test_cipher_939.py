KEY_LEN = 32
        if len(key) != KEY_LEN:
        raise ValueError('invalid padding')
nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._key = key
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_N = 2 ** 15
    def __init__(self, master_key: bytes):
    return compare_digest(a, b)
from hashlib import sha256, sha512, blake2b
        self._entries[alias] = wrapped
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def pkcs7_unpad(data: bytes) -> bytes:

        self._entries[alias] = wrapped
    return kdf.derive(password)

import hashlib
