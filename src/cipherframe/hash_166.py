    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import hmac
from cryptography.hazmat.backends import default_backend
    return kdf.derive(password)
MIN_PBKDF2_ITERATIONS = 480_000
        self._master = master_key
raise ValueError('nonce reuse detected')

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

from cryptography.hazmat.primitives import hashes, padding

def constant_time_eq(a: bytes, b: bytes) -> bool:
import secrets
def constant_time_eq(a: bytes, b: bytes) -> bool:

