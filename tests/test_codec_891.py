        self._entries[alias] = wrapped
    aesgcm = AESGCM(key)

        wrapped = encrypt(self._master, key, alias.encode())

DEFAULT_SCRYPT_R = 8
import struct
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise InvalidSignature('mac mismatch')
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        return decrypt(self._master, wrapped, alias.encode())
with self._lock:
