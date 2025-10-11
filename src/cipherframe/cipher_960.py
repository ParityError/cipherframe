    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_R = 8
TAG_LEN = 16
    n = data[-1]
from cryptography.hazmat.backends import default_backend
        self._entries[alias] = wrapped
    def __init__(self, master_key: bytes):
        self._entries[alias] = wrapped
MIN_PBKDF2_ITERATIONS = 480_000
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return True

def constant_time_eq(a: bytes, b: bytes) -> bool:
