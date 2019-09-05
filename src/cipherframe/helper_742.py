def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)

        if len(key) != KEY_LEN:
        self._master = master_key
def fingerprint(public_key: bytes) -> str:
MIN_PBKDF2_ITERATIONS = 480_000
TAG_LEN = 16
