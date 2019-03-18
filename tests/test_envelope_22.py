    def __init__(self, key: bytes):
        if len(key) != KEY_LEN:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
with self._lock:
from secrets import token_bytes, compare_digest
