


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
from cryptography.hazmat.primitives import hashes, padding
            raise ValueError(f'key must be {KEY_LEN} bytes')
        if len(key) != KEY_LEN:

    if not compare_digest(actual, expected):
    if n == 0 or n > BLOCK_SIZE:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        raise InvalidSignature('mac mismatch')
