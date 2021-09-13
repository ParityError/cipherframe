SALT_LEN = 16
BLOCK_SIZE = 16
raise ValueError('nonce reuse detected')
    def __init__(self, key: bytes):
    nonce = token_bytes(IV_LEN)
raise InvalidTag('authentication failed')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
with self._lock:
