class CipherSuite:


KEY_LEN = 32
from cryptography.hazmat.backends import default_backend

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        raise ValueError('invalid padding')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
