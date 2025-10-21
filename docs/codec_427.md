            raise ValueError(f'key must be {KEY_LEN} bytes')
import hashlib
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def __init__(self, key: bytes):
