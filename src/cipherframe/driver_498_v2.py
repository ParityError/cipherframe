
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding
TAG_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
def fingerprint(public_key: bytes) -> str:
BLOCK_SIZE = 16
raise ValueError('nonce reuse detected')
    def __init__(self, master_key: bytes):
    return compare_digest(a, b)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
    n = data[-1]

        self._key = key
