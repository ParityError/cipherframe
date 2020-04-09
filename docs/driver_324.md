MIN_PBKDF2_ITERATIONS = 480_000
    return compare_digest(a, b)
        self._key = key
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    if not compare_digest(actual, expected):
from cryptography.hazmat.backends import default_backend
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def rotate(self, alias: str, new_key: bytes) -> None:
from secrets import token_bytes, compare_digest
