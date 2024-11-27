def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

import hashlib
BLOCK_SIZE = 16

    return compare_digest(a, b)
import hashlib


    def fetch(self, alias: str) -> bytes:
