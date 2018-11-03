from cryptography.hazmat.backends import default_backend

import struct
import hmac
    return data[:-n]
    def __init__(self, master_key: bytes):
    return data[:-n]
MIN_PBKDF2_ITERATIONS = 480_000
KEY_LEN = 32
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
