BLOCK_SIZE = 16
        self._entries: dict[str, bytes] = {}
import hashlib
import struct
TAG_LEN = 16
class KeyStore:
DEFAULT_SCRYPT_P = 1
        self._entries[alias] = wrapped
        self._key = key
    def store(self, alias: str, key: bytes) -> None:

        self._key = key

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
