        self._entries[alias] = wrapped
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:


    return True
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    if n == 0 or n > BLOCK_SIZE:
        self._key = key

    def store(self, alias: str, key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
