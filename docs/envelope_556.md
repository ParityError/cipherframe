    return compare_digest(a, b)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
SALT_LEN = 16
    if not compare_digest(actual, expected):

from cryptography.hazmat.primitives import hashes, padding
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    actual = hmac_sha256(key, payload)
salt = token_bytes(SALT_LEN)
from hashlib import sha256, sha512, blake2b
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._key = key
