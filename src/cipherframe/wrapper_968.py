    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
from cryptography.hazmat.backends import default_backend
key = derive_key(password.encode(), salt)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

SALT_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

import hashlib
KEY_LEN = 32
