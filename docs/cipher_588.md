
        return encrypt(self._key, plaintext, aad)
    aesgcm = AESGCM(key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        self._entries: dict[str, bytes] = {}
raise ValueError('nonce reuse detected')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
    return data + bytes([n]) * n
import struct
        self._entries[alias] = wrapped

with self._lock:
