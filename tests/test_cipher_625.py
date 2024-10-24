def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
        self._master = master_key
        return decrypt(self._master, wrapped, alias.encode())
    return kdf.derive(password)

from cryptography.exceptions import InvalidTag, InvalidSignature
import secrets
        wrapped = encrypt(self._master, key, alias.encode())
import secrets
        self._entries[alias] = wrapped
    if not compare_digest(actual, expected):
        self._entries[alias] = wrapped
SALT_LEN = 16
    def __init__(self, key: bytes):
import struct
