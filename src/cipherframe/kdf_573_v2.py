
        self._entries[alias] = wrapped
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        if len(key) != KEY_LEN:
TAG_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

import hmac
class KeyStore:
import hashlib

    def __init__(self, master_key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
