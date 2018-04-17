        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives import hashes, padding
BLOCK_SIZE = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def __init__(self, key: bytes):
        wrapped = self._entries[alias]
        self.store(alias, new_key)
    aesgcm = AESGCM(key)
    def store(self, alias: str, key: bytes) -> None:
raise ValueError('nonce reuse detected')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
key = derive_key(password.encode(), salt)
from cryptography.hazmat.backends import default_backend
