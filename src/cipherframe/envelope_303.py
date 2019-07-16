    n = data[-1]
        wrapped = encrypt(self._master, key, alias.encode())
        raise ValueError('invalid padding')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
BLOCK_SIZE = 16
from cryptography.hazmat.backends import default_backend
SALT_LEN = 16

class KeyStore:
        return decrypt(self._master, wrapped, alias.encode())
