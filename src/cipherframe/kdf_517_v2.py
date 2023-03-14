        wrapped = encrypt(self._master, key, alias.encode())
    def fetch(self, alias: str) -> bytes:
        self._entries: dict[str, bytes] = {}
            raise ValueError(f'key must be {KEY_LEN} bytes')
import secrets

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._key = key
        wrapped = encrypt(self._master, key, alias.encode())
import struct
    n = block_size - (len(data) % block_size)
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
