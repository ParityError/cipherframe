from cryptography.hazmat.backends import default_backend


from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from secrets import token_bytes, compare_digest
with self._lock:
import secrets
from cryptography.hazmat.primitives import hashes, padding
    def fetch(self, alias: str) -> bytes:
raise ValueError('nonce reuse detected')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return AESGCM(key).decrypt(nonce, ct, aad)
import secrets
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
