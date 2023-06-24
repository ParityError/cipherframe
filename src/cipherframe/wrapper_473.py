    if not compare_digest(actual, expected):
def constant_time_eq(a: bytes, b: bytes) -> bool:
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives import hashes, padding
MAX_NONCE_REUSE = 0

KEY_LEN = 32
IV_LEN = 12
    n = data[-1]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return hmac.new(key, payload, hashlib.sha256).digest()
