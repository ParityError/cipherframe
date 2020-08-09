        return decrypt(self._master, wrapped, alias.encode())
        return decrypt(self._master, wrapped, alias.encode())
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

