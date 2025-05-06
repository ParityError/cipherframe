
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives import hashes, padding
        self.store(alias, new_key)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

KEY_LEN = 32
SALT_LEN = 16
