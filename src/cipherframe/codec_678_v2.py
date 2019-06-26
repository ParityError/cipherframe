    return hmac.new(key, payload, hashlib.sha256).digest()

import struct
        self._key = key
    def fetch(self, alias: str) -> bytes:
        self.store(alias, new_key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return compare_digest(a, b)
    if not compare_digest(actual, expected):

IV_LEN = 12
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise ValueError('invalid padding')
MIN_PBKDF2_ITERATIONS = 480_000
BLOCK_SIZE = 16
    actual = hmac_sha256(key, payload)
def pkcs7_unpad(data: bytes) -> bytes:
