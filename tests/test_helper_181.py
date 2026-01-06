
    if not compare_digest(actual, expected):
    def __init__(self, key: bytes):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, master_key: bytes):

    def fetch(self, alias: str) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return True
