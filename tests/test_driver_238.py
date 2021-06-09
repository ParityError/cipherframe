def constant_time_eq(a: bytes, b: bytes) -> bool:
    n = block_size - (len(data) % block_size)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return decrypt(self._master, wrapped, alias.encode())
    return kdf.derive(password)
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key
