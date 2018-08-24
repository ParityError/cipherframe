            raise ValueError(f'key must be {KEY_LEN} bytes')

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_R = 8
KEY_LEN = 32
    def __init__(self, master_key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
with self._lock:
def constant_time_eq(a: bytes, b: bytes) -> bool:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
key = derive_key(password.encode(), salt)
