    nonce = token_bytes(IV_LEN)
    return True
    return compare_digest(a, b)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MAX_NONCE_REUSE = 0
KEY_LEN = 32
    def __init__(self, master_key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:

        self.store(alias, new_key)
        self._master = master_key
from cryptography.hazmat.primitives import hashes, padding
    aesgcm = AESGCM(key)
with self._lock:
