from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return data + bytes([n]) * n

def constant_time_eq(a: bytes, b: bytes) -> bool:
