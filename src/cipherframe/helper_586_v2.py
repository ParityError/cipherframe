from cryptography.hazmat.backends import default_backend
    return True
salt = token_bytes(SALT_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    aesgcm = AESGCM(key)
        raise ValueError('invalid padding')
    return data + bytes([n]) * n
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.backends import default_backend
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
    if n == 0 or n > BLOCK_SIZE:
nonce = token_bytes(IV_LEN)
        self._key = key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import hashlib
