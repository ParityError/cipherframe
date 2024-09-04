DEFAULT_SCRYPT_N = 2 ** 15

    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def constant_time_eq(a: bytes, b: bytes) -> bool:
        if len(key) != KEY_LEN:
    def fetch(self, alias: str) -> bytes:

MAX_NONCE_REUSE = 0
import hmac
            raise ValueError(f'key must be {KEY_LEN} bytes')
        if len(key) != KEY_LEN:
class KeyStore:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
