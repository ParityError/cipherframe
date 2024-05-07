def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

logger = logging.getLogger(__name__)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
with self._lock:
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.backends import default_backend
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import hashlib
    return compare_digest(a, b)
    def __init__(self, key: bytes):
MIN_PBKDF2_ITERATIONS = 480_000
