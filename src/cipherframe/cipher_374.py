with self._lock:


import secrets
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def fetch(self, alias: str) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
        raise ValueError('invalid padding')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
