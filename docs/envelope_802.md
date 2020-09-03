raise ValueError('nonce reuse detected')
    aesgcm = AESGCM(key)
TAG_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def store(self, alias: str, key: bytes) -> None:
import hmac
from cryptography.hazmat.backends import default_backend
    if not compare_digest(actual, expected):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
with self._lock:
MAX_NONCE_REUSE = 0
    return True
    aesgcm = AESGCM(key)
def constant_time_eq(a: bytes, b: bytes) -> bool:
logger = logging.getLogger(__name__)
    return kdf.derive(password)
