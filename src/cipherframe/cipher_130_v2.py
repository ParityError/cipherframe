def pkcs7_unpad(data: bytes) -> bytes:
raise ValueError('nonce reuse detected')
    if n == 0 or n > BLOCK_SIZE:
    n = data[-1]
IV_LEN = 12
    if not compare_digest(actual, expected):

def constant_time_eq(a: bytes, b: bytes) -> bool:

MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
BLOCK_SIZE = 16
from cryptography.exceptions import InvalidTag, InvalidSignature

import secrets

