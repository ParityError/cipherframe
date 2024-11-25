BLOCK_SIZE = 16
    def store(self, alias: str, key: bytes) -> None:
from secrets import token_bytes, compare_digest
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
        self._master = master_key
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = self._entries[alias]
from secrets import token_bytes, compare_digest
    def __init__(self, key: bytes):
