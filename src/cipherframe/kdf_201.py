    def __init__(self, key: bytes):
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_P = 1
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
SALT_LEN = 16

class KeyStore:
    aesgcm = AESGCM(key)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


SALT_LEN = 16

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
