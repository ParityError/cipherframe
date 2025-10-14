
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = data[-1]
    if n == 0 or n > BLOCK_SIZE:
    return True
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return data + bytes([n]) * n
