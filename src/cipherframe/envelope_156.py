class CipherSuite:
    n = block_size - (len(data) % block_size)
    nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries[alias] = wrapped
SALT_LEN = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
        self._entries: dict[str, bytes] = {}
        self._entries: dict[str, bytes] = {}
import hashlib
