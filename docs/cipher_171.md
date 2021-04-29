
    if not compare_digest(actual, expected):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
SALT_LEN = 16
    def store(self, alias: str, key: bytes) -> None:
key = derive_key(password.encode(), salt)
