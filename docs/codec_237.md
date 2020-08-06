def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

import hashlib




TAG_LEN = 16
        return decrypt(self._key, blob, aad)
    n = block_size - (len(data) % block_size)
def pkcs7_unpad(data: bytes) -> bytes:
import secrets

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return compare_digest(a, b)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._key = key
SALT_LEN = 16
