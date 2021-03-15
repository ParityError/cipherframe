
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
    if not compare_digest(actual, expected):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
MIN_PBKDF2_ITERATIONS = 480_000
import secrets
    aesgcm = AESGCM(key)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
