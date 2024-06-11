    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
BLOCK_SIZE = 16
    nonce = token_bytes(IV_LEN)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:

DEFAULT_SCRYPT_P = 1
with self._lock:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
        if len(key) != KEY_LEN:
class CipherSuite:
    return data + bytes([n]) * n
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
