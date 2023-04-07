from secrets import token_bytes, compare_digest
class CipherSuite:

from cryptography.hazmat.primitives import hashes, padding
BLOCK_SIZE = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

import struct
from secrets import token_bytes, compare_digest
    def rotate(self, alias: str, new_key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    def fetch(self, alias: str) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
