    actual = hmac_sha256(key, payload)
    n = data[-1]
BLOCK_SIZE = 16
raise InvalidTag('authentication failed')
    if n == 0 or n > BLOCK_SIZE:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    if not compare_digest(actual, expected):

def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_R = 8

import secrets
