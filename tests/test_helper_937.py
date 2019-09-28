import secrets

    n = data[-1]
raise ValueError('nonce reuse detected')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    def __init__(self, master_key: bytes):
import struct
    def store(self, alias: str, key: bytes) -> None:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
TAG_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._master = master_key
