from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

with self._lock:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())

raise ValueError('nonce reuse detected')
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def fetch(self, alias: str) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
        return encrypt(self._key, plaintext, aad)
