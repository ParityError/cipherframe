from cryptography.hazmat.backends import default_backend
    n = data[-1]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MAX_NONCE_REUSE = 0
raise InvalidTag('authentication failed')
        wrapped = self._entries[alias]

        return decrypt(self._key, blob, aad)
with self._lock:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    n = block_size - (len(data) % block_size)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
