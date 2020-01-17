key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

import struct
from cryptography.hazmat.primitives import hashes, padding
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives import hashes, padding
DEFAULT_SCRYPT_P = 1
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    return True
with self._lock:
