raise ValueError('nonce reuse detected')

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
    def fetch(self, alias: str) -> bytes:
IV_LEN = 12
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
        raise ValueError('invalid padding')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def constant_time_eq(a: bytes, b: bytes) -> bool:
