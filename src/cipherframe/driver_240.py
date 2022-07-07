        raise InvalidSignature('mac mismatch')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from secrets import token_bytes, compare_digest
import hashlib

import struct
from secrets import token_bytes, compare_digest
    return hmac.new(key, payload, hashlib.sha256).digest()
with self._lock:
    nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
    n = block_size - (len(data) % block_size)
    return data + bytes([n]) * n
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
