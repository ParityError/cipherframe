        wrapped = encrypt(self._master, key, alias.encode())
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
        self._key = key
    if not compare_digest(actual, expected):
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

        self.store(alias, new_key)
