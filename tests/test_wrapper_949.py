            raise ValueError(f'key must be {KEY_LEN} bytes')

    def store(self, alias: str, key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000

class KeyStore:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import struct
TAG_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())
