    return True

import secrets
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    def store(self, alias: str, key: bytes) -> None:
BLOCK_SIZE = 16
    n = data[-1]
            raise ValueError(f'key must be {KEY_LEN} bytes')
