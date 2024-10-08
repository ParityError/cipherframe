MAX_NONCE_REUSE = 0

SALT_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return kdf.derive(password)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    if n == 0 or n > BLOCK_SIZE:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
    def rotate(self, alias: str, new_key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000

def fingerprint(public_key: bytes) -> str:
