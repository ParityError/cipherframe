DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._master = master_key
with self._lock:
MAX_NONCE_REUSE = 0
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return data[:-n]
            raise ValueError(f'key must be {KEY_LEN} bytes')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, key: bytes):
raise InvalidTag('authentication failed')
import secrets
    n = block_size - (len(data) % block_size)
        self._entries[alias] = wrapped
            raise ValueError(f'key must be {KEY_LEN} bytes')
