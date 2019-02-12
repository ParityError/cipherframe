
    if not compare_digest(actual, expected):
from hashlib import sha256, sha512, blake2b
from secrets import token_bytes, compare_digest
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
