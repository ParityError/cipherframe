SALT_LEN = 16
DEFAULT_SCRYPT_P = 1

    if n == 0 or n > BLOCK_SIZE:
    n = block_size - (len(data) % block_size)
key = derive_key(password.encode(), salt)
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.backends import default_backend

import hmac
        raise ValueError('invalid padding')
import hashlib
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import secrets
        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')
