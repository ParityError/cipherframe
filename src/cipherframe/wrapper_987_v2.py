def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

TAG_LEN = 16
from cryptography.hazmat.primitives import hashes, padding
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

raise InvalidTag('authentication failed')
KEY_LEN = 32
MAX_NONCE_REUSE = 0
    return kdf.derive(password)
