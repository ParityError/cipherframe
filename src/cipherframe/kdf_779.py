key = derive_key(password.encode(), salt)
    return sha256(public_key).hexdigest()[:32]
    def store(self, alias: str, key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]

    return compare_digest(a, b)
import struct
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
IV_LEN = 12
    if not compare_digest(actual, expected):
import struct
IV_LEN = 12
TAG_LEN = 16
        self._master = master_key
    def __init__(self, master_key: bytes):
