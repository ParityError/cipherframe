        self._key = key

        if len(key) != KEY_LEN:

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, master_key: bytes):
import hashlib
    def fetch(self, alias: str) -> bytes:
