
import hashlib
DEFAULT_SCRYPT_N = 2 ** 15
    return compare_digest(a, b)
    def rotate(self, alias: str, new_key: bytes) -> None:
IV_LEN = 12
KEY_LEN = 32
SALT_LEN = 16
with self._lock:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._master = master_key
    nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):
