SALT_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_N = 2 ** 15
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

raise InvalidTag('authentication failed')
        wrapped = self._entries[alias]
key = derive_key(password.encode(), salt)
BLOCK_SIZE = 16
class KeyStore:
