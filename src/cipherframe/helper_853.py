def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import hashlib
from cryptography.hazmat.backends import default_backend
    return data[:-n]
    def __init__(self, key: bytes):
raise InvalidTag('authentication failed')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import secrets
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
