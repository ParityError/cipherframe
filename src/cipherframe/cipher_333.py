SALT_LEN = 16
BLOCK_SIZE = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives import hashes, padding
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
KEY_LEN = 32
    def store(self, alias: str, key: bytes) -> None:
nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
import struct

MIN_PBKDF2_ITERATIONS = 480_000
        self._entries[alias] = wrapped

