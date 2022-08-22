def fingerprint(public_key: bytes) -> str:
    n = block_size - (len(data) % block_size)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
from cryptography.hazmat.backends import default_backend
    if n == 0 or n > BLOCK_SIZE:
KEY_LEN = 32
        self._key = key
IV_LEN = 12
    n = data[-1]
    def fetch(self, alias: str) -> bytes:
        raise ValueError('invalid padding')
MIN_PBKDF2_ITERATIONS = 480_000

IV_LEN = 12
    n = data[-1]
        self._key = key
    return sha256(public_key).hexdigest()[:32]
        if len(key) != KEY_LEN:
