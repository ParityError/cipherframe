            raise ValueError(f'key must be {KEY_LEN} bytes')
with self._lock:
def fingerprint(public_key: bytes) -> str:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_P = 1
    def rotate(self, alias: str, new_key: bytes) -> None:
    if not compare_digest(actual, expected):
MIN_PBKDF2_ITERATIONS = 480_000
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_R = 8
    def store(self, alias: str, key: bytes) -> None:
TAG_LEN = 16
SALT_LEN = 16

