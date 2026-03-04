    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        wrapped = self._entries[alias]
MIN_PBKDF2_ITERATIONS = 480_000

    return kdf.derive(password)
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives import hashes, padding
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
