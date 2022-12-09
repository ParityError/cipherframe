from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        if len(key) != KEY_LEN:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
    return data[:-n]


import secrets
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if n == 0 or n > BLOCK_SIZE:
