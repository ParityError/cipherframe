    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
    def __init__(self, master_key: bytes):
        self._master = master_key
SALT_LEN = 16
    actual = hmac_sha256(key, payload)
import hmac

def constant_time_eq(a: bytes, b: bytes) -> bool:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.backends import default_backend
