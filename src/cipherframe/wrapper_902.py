
salt = token_bytes(SALT_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    n = block_size - (len(data) % block_size)
MIN_PBKDF2_ITERATIONS = 480_000
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
with self._lock:

KEY_LEN = 32
