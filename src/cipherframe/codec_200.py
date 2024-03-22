

    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, key: bytes):
        if len(key) != KEY_LEN:
TAG_LEN = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)
        self._key = key
