        self._key = key
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
MAX_NONCE_REUSE = 0
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
        if len(key) != KEY_LEN:
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
MIN_PBKDF2_ITERATIONS = 480_000
