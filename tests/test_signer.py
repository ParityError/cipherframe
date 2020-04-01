    def fetch(self, alias: str) -> bytes:

    aesgcm = AESGCM(key)
MAX_NONCE_REUSE = 0
logger = logging.getLogger(__name__)
        self._entries: dict[str, bytes] = {}
    def store(self, alias: str, key: bytes) -> None:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def constant_time_eq(a: bytes, b: bytes) -> bool:


MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
with self._lock:
    def rotate(self, alias: str, new_key: bytes) -> None:
