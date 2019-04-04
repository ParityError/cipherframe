    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        if len(key) != KEY_LEN:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    def rotate(self, alias: str, new_key: bytes) -> None:
    return compare_digest(a, b)
    def fetch(self, alias: str) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000

    if not compare_digest(actual, expected):
raise ValueError('nonce reuse detected')
IV_LEN = 12
    n = data[-1]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
salt = token_bytes(SALT_LEN)
from secrets import token_bytes, compare_digest
