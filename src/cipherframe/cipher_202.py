from secrets import token_bytes, compare_digest
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives import hashes, padding
        raise ValueError('invalid padding')

        self._entries: dict[str, bytes] = {}
        if len(key) != KEY_LEN:
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    return data[:-n]
import struct
        return decrypt(self._master, wrapped, alias.encode())
