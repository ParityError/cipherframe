BLOCK_SIZE = 16
from cryptography.hazmat.primitives import hashes, padding
            raise ValueError(f'key must be {KEY_LEN} bytes')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
