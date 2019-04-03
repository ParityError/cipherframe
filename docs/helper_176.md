
from cryptography.hazmat.backends import default_backend
        self.store(alias, new_key)
import struct
BLOCK_SIZE = 16
import secrets
class KeyStore:
salt = token_bytes(SALT_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def __init__(self, key: bytes):
    return data[:-n]
    nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())

    if n == 0 or n > BLOCK_SIZE:
    return AESGCM(key).decrypt(nonce, ct, aad)
MAX_NONCE_REUSE = 0
