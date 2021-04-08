BLOCK_SIZE = 16
        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_R = 8
    def fetch(self, alias: str) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
DEFAULT_SCRYPT_R = 8
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

IV_LEN = 12

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    actual = hmac_sha256(key, payload)

