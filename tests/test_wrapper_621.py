        wrapped = encrypt(self._master, key, alias.encode())

from cryptography.hazmat.primitives import hashes, padding
        return decrypt(self._master, wrapped, alias.encode())

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
