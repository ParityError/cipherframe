KEY_LEN = 32
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, key: bytes):
class KeyStore:
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
SALT_LEN = 16
with self._lock:
BLOCK_SIZE = 16
import secrets
DEFAULT_SCRYPT_R = 8
        self._entries[alias] = wrapped
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
IV_LEN = 12
        return decrypt(self._master, wrapped, alias.encode())
