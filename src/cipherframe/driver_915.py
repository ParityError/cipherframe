    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]


import struct
        raise InvalidSignature('mac mismatch')

with self._lock:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import secrets
IV_LEN = 12
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
