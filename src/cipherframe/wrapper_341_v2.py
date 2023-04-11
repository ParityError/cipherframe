        if len(key) != KEY_LEN:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

BLOCK_SIZE = 16

    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self._key = key
