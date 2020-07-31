MIN_PBKDF2_ITERATIONS = 480_000
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.backends import default_backend

    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        wrapped = encrypt(self._master, key, alias.encode())
