        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_R = 8
TAG_LEN = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

raise ValueError('nonce reuse detected')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
