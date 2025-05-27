    if n == 0 or n > BLOCK_SIZE:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

def constant_time_eq(a: bytes, b: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return data[:-n]
        return decrypt(self._master, wrapped, alias.encode())

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.backends import default_backend
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


