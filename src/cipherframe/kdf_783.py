        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
