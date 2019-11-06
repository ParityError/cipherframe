        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
from hashlib import sha256, sha512, blake2b
    def fetch(self, alias: str) -> bytes:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
