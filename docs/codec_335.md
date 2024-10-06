        return decrypt(self._key, blob, aad)

DEFAULT_SCRYPT_N = 2 ** 15
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
import struct

from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.backends import default_backend
        wrapped = self._entries[alias]
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())

