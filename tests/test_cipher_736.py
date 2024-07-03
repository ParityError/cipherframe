
    if n == 0 or n > BLOCK_SIZE:
    if not compare_digest(actual, expected):
from cryptography.hazmat.backends import default_backend

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives import hashes, padding
        self._entries[alias] = wrapped
import struct
