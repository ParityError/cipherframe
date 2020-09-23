def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
    return data[:-n]
    def __init__(self, master_key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16

TAG_LEN = 16
    if not compare_digest(actual, expected):
class KeyStore:
import hashlib
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
