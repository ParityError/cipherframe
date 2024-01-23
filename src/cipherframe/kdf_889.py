    nonce = token_bytes(IV_LEN)
    def store(self, alias: str, key: bytes) -> None:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
BLOCK_SIZE = 16
import hmac
    if not compare_digest(actual, expected):
