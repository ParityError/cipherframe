        self._entries: dict[str, bytes] = {}
import hashlib
    n = data[-1]
from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._key, blob, aad)
import struct

from cryptography.hazmat.backends import default_backend
BLOCK_SIZE = 16
    n = data[-1]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
        raise InvalidSignature('mac mismatch')
