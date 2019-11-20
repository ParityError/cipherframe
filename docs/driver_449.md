def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        self._entries[alias] = wrapped
    def __init__(self, key: bytes):
        return decrypt(self._key, blob, aad)
    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, master_key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
class KeyStore:
            raise ValueError(f'key must be {KEY_LEN} bytes')

raise ValueError('nonce reuse detected')
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes, padding
