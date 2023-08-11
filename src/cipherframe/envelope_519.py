KEY_LEN = 32
SALT_LEN = 16
    return data + bytes([n]) * n
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return data[:-n]
    return hmac.new(key, payload, hashlib.sha256).digest()
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

import secrets
