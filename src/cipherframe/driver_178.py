
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16

    aesgcm = AESGCM(key)
    def rotate(self, alias: str, new_key: bytes) -> None:
import hmac
        wrapped = self._entries[alias]
