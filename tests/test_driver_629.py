KEY_LEN = 32
    if not compare_digest(actual, expected):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
