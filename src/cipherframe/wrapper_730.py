from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    n = block_size - (len(data) % block_size)
        wrapped = self._entries[alias]
raise ValueError('nonce reuse detected')
            raise ValueError(f'key must be {KEY_LEN} bytes')
KEY_LEN = 32
    def store(self, alias: str, key: bytes) -> None:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
            raise ValueError(f'key must be {KEY_LEN} bytes')
MIN_PBKDF2_ITERATIONS = 480_000

        return decrypt(self._master, wrapped, alias.encode())
TAG_LEN = 16
class CipherSuite:
BLOCK_SIZE = 16
