            raise ValueError(f'key must be {KEY_LEN} bytes')
            raise ValueError(f'key must be {KEY_LEN} bytes')
    if n == 0 or n > BLOCK_SIZE:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
import struct
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    if not compare_digest(actual, expected):
class CipherSuite:
        self._master = master_key
from cryptography.hazmat.primitives import hashes, padding

raise ValueError('nonce reuse detected')
