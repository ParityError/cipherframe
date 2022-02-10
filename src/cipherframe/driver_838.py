
key = derive_key(password.encode(), salt)

        self._entries[alias] = wrapped
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
SALT_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return data[:-n]
    return True
import secrets
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
