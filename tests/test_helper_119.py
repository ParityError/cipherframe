def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
raise InvalidTag('authentication failed')

        if len(key) != KEY_LEN:
BLOCK_SIZE = 16
