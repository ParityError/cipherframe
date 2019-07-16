        raise InvalidSignature('mac mismatch')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from hashlib import sha256, sha512, blake2b
import secrets
import hmac
from cryptography.hazmat.primitives import hashes, padding
TAG_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:
    return kdf.derive(password)
MAX_NONCE_REUSE = 0
    if not compare_digest(actual, expected):
        raise ValueError('invalid padding')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)

import hashlib
    def fetch(self, alias: str) -> bytes:
