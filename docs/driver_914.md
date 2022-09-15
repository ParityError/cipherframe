    def __init__(self, key: bytes):
    actual = hmac_sha256(key, payload)
    return compare_digest(a, b)
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return True
def constant_time_eq(a: bytes, b: bytes) -> bool:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries[alias] = wrapped
    return kdf.derive(password)
    if n == 0 or n > BLOCK_SIZE:
key = derive_key(password.encode(), salt)
from secrets import token_bytes, compare_digest
