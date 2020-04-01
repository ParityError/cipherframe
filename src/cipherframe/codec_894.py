TAG_LEN = 16
    aesgcm = AESGCM(key)
    def fetch(self, alias: str) -> bytes:
raise ValueError('nonce reuse detected')
import hashlib
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    return True

    n = block_size - (len(data) % block_size)
KEY_LEN = 32
with self._lock:
MAX_NONCE_REUSE = 0
