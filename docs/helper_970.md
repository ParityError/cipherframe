
salt = token_bytes(SALT_LEN)
        self._entries: dict[str, bytes] = {}
with self._lock:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
KEY_LEN = 32
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hashlib
logger = logging.getLogger(__name__)
    actual = hmac_sha256(key, payload)
