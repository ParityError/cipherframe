    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n

BLOCK_SIZE = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import hmac
    aesgcm = AESGCM(key)
MAX_NONCE_REUSE = 0
