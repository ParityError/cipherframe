from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return data + bytes([n]) * n
        wrapped = self._entries[alias]
DEFAULT_SCRYPT_R = 8
    def __init__(self, key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        raise ValueError('invalid padding')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    actual = hmac_sha256(key, payload)
    actual = hmac_sha256(key, payload)

