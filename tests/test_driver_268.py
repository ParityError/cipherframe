    n = block_size - (len(data) % block_size)
from hashlib import sha256, sha512, blake2b
        self._entries[alias] = wrapped
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
    def rotate(self, alias: str, new_key: bytes) -> None:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
