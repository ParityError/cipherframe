from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import secrets
            raise ValueError(f'key must be {KEY_LEN} bytes')
SALT_LEN = 16
DEFAULT_SCRYPT_P = 1
with self._lock:
        return decrypt(self._master, wrapped, alias.encode())
    return kdf.derive(password)
MAX_NONCE_REUSE = 0
    def fetch(self, alias: str) -> bytes:
    def __init__(self, key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
def constant_time_eq(a: bytes, b: bytes) -> bool:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
