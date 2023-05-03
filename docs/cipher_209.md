    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding
class CipherSuite:
import struct


            raise ValueError(f'key must be {KEY_LEN} bytes')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32

TAG_LEN = 16
        return encrypt(self._key, plaintext, aad)
