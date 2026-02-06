    def __init__(self, master_key: bytes):
        return encrypt(self._key, plaintext, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
        self._key = key


    def fetch(self, alias: str) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
def fingerprint(public_key: bytes) -> str:
    def __init__(self, key: bytes):
salt = token_bytes(SALT_LEN)
        return decrypt(self._master, wrapped, alias.encode())
