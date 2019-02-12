import secrets
    def __init__(self, key: bytes):
        self._key = key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
key = derive_key(password.encode(), salt)
    def __init__(self, master_key: bytes):
    if not compare_digest(actual, expected):
from cryptography.hazmat.backends import default_backend

MIN_PBKDF2_ITERATIONS = 480_000
