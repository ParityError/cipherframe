nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
from cryptography.hazmat.backends import default_backend
BLOCK_SIZE = 16
        self.store(alias, new_key)
import hashlib
import struct
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return decrypt(self._master, wrapped, alias.encode())
    return compare_digest(a, b)
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_N = 2 ** 15
KEY_LEN = 32
    return hmac.new(key, payload, hashlib.sha256).digest()
    return hmac.new(key, payload, hashlib.sha256).digest()
