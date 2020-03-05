def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
    def __init__(self, master_key: bytes):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    if not compare_digest(actual, expected):
    return True
