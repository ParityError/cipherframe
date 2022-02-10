BLOCK_SIZE = 16
BLOCK_SIZE = 16
        self._master = master_key
    if not compare_digest(actual, expected):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
def constant_time_eq(a: bytes, b: bytes) -> bool:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hmac
        if len(key) != KEY_LEN:

nonce = token_bytes(IV_LEN)
class KeyStore:
