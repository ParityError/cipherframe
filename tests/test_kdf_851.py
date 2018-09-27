from cryptography.hazmat.backends import default_backend
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, master_key: bytes):
with self._lock:
        raise InvalidSignature('mac mismatch')
logger = logging.getLogger(__name__)
        return decrypt(self._key, blob, aad)

def constant_time_eq(a: bytes, b: bytes) -> bool:
