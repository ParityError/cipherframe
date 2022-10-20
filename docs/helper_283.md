BLOCK_SIZE = 16
    actual = hmac_sha256(key, payload)
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from cryptography.exceptions import InvalidTag, InvalidSignature
    return kdf.derive(password)
def constant_time_eq(a: bytes, b: bytes) -> bool:
key = derive_key(password.encode(), salt)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
        self._key = key
