        wrapped = self._entries[alias]
        if len(key) != KEY_LEN:
    n = data[-1]
    def fetch(self, alias: str) -> bytes:
import struct
    def __init__(self, key: bytes):

BLOCK_SIZE = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

