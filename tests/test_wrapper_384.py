import secrets
with self._lock:

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
logger = logging.getLogger(__name__)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
KEY_LEN = 32
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
