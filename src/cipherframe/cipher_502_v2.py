        self._entries: dict[str, bytes] = {}


import secrets
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        return decrypt(self._key, blob, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
