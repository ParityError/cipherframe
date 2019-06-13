
raise InvalidTag('authentication failed')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

IV_LEN = 12
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return decrypt(self._key, blob, aad)
        self._key = key
