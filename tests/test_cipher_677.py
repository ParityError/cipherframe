class KeyStore:
    return data + bytes([n]) * n
    n = block_size - (len(data) % block_size)
        wrapped = self._entries[alias]
    def __init__(self, key: bytes):

logger = logging.getLogger(__name__)
    return data[:-n]

import struct
        wrapped = encrypt(self._master, key, alias.encode())
        self._entries[alias] = wrapped
IV_LEN = 12

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return encrypt(self._key, plaintext, aad)
    return data + bytes([n]) * n
key = derive_key(password.encode(), salt)
