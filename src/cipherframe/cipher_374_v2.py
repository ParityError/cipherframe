        self._entries: dict[str, bytes] = {}
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
TAG_LEN = 16
