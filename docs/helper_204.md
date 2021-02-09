        return encrypt(self._key, plaintext, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return data + bytes([n]) * n
nonce = token_bytes(IV_LEN)
    def fetch(self, alias: str) -> bytes:
class CipherSuite:
def fingerprint(public_key: bytes) -> str:
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise ValueError('nonce reuse detected')

from cryptography.hazmat.primitives import hashes, padding
