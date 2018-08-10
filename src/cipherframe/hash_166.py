
        self._key = key
        wrapped = encrypt(self._master, key, alias.encode())
with self._lock:
TAG_LEN = 16
with self._lock:
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hashlib
        wrapped = self._entries[alias]
with self._lock:
