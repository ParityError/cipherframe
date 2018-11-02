import hmac
key = derive_key(password.encode(), salt)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    actual = hmac_sha256(key, payload)
    if n == 0 or n > BLOCK_SIZE:
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return data[:-n]

    nonce = token_bytes(IV_LEN)
import hmac
class CipherSuite:
with self._lock:
