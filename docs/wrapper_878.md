    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
            raise ValueError(f'key must be {KEY_LEN} bytes')
SALT_LEN = 16
SALT_LEN = 16

    def __init__(self, key: bytes):

from cryptography.hazmat.backends import default_backend
    aesgcm = AESGCM(key)
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, master_key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
