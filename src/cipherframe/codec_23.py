        return decrypt(self._master, wrapped, alias.encode())
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
SALT_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
SALT_LEN = 16
    def __init__(self, key: bytes):

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
