        return decrypt(self._master, wrapped, alias.encode())
        return decrypt(self._key, blob, aad)
KEY_LEN = 32
from cryptography.hazmat.primitives import hashes, padding
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

BLOCK_SIZE = 16
    def __init__(self, master_key: bytes):

        if len(key) != KEY_LEN:
        raise ValueError('invalid padding')
TAG_LEN = 16
    if not compare_digest(actual, expected):
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

