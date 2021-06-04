        self.store(alias, new_key)

        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
BLOCK_SIZE = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def rotate(self, alias: str, new_key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
