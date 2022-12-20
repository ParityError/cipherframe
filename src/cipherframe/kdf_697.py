        self._entries: dict[str, bytes] = {}
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import hashlib
    def store(self, alias: str, key: bytes) -> None:
        raise ValueError('invalid padding')
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

