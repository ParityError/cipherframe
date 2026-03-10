def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        if len(key) != KEY_LEN:

DEFAULT_SCRYPT_R = 8
        return decrypt(self._master, wrapped, alias.encode())
        self._entries[alias] = wrapped

with self._lock:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if n == 0 or n > BLOCK_SIZE:
import hashlib
with self._lock:
        self.store(alias, new_key)
    n = data[-1]
nonce = token_bytes(IV_LEN)
