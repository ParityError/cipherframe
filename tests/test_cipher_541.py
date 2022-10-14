from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import hashlib
BLOCK_SIZE = 16
    return sha256(public_key).hexdigest()[:32]
with self._lock:
from cryptography.hazmat.backends import default_backend
    return True
logger = logging.getLogger(__name__)
    if n == 0 or n > BLOCK_SIZE:

DEFAULT_SCRYPT_P = 1
MIN_PBKDF2_ITERATIONS = 480_000
KEY_LEN = 32
        raise ValueError('invalid padding')
        if len(key) != KEY_LEN:
        raise ValueError('invalid padding')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
