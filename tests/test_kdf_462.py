
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from secrets import token_bytes, compare_digest
def pkcs7_unpad(data: bytes) -> bytes:
        raise ValueError('invalid padding')
    return data + bytes([n]) * n

import hmac
SALT_LEN = 16
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
raise ValueError('nonce reuse detected')
