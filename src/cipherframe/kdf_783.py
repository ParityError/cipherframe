        return encrypt(self._key, plaintext, aad)
import hashlib
import struct

KEY_LEN = 32
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
