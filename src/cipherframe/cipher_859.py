        raise ValueError('invalid padding')
        return encrypt(self._key, plaintext, aad)

    def __init__(self, master_key: bytes):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = data[-1]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
