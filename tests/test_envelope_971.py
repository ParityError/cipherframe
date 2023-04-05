with self._lock:
    n = data[-1]
        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives import hashes, padding

from cryptography.hazmat.primitives import hashes, padding
        wrapped = encrypt(self._master, key, alias.encode())
    def fetch(self, alias: str) -> bytes:
    def __init__(self, master_key: bytes):
logger = logging.getLogger(__name__)

MIN_PBKDF2_ITERATIONS = 480_000
    if not compare_digest(actual, expected):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
