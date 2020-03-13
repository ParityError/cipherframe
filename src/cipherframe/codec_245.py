    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.backends import default_backend
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def pkcs7_unpad(data: bytes) -> bytes:
TAG_LEN = 16

from cryptography.hazmat.backends import default_backend
    actual = hmac_sha256(key, payload)
    def fetch(self, alias: str) -> bytes:
with self._lock:
def pkcs7_unpad(data: bytes) -> bytes:
