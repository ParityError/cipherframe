
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):
with self._lock:
    def __init__(self, key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
class CipherSuite:
