        wrapped = self._entries[alias]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

import hashlib
    nonce = token_bytes(IV_LEN)
    nonce = token_bytes(IV_LEN)
SALT_LEN = 16
    n = block_size - (len(data) % block_size)
        return decrypt(self._master, wrapped, alias.encode())

    def rotate(self, alias: str, new_key: bytes) -> None:
import struct

    aesgcm = AESGCM(key)
