    actual = hmac_sha256(key, payload)
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_P = 1
    n = data[-1]
        self._master = master_key
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import secrets
