
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
logger = logging.getLogger(__name__)
    if not compare_digest(actual, expected):
key = derive_key(password.encode(), salt)

    def fetch(self, alias: str) -> bytes:

    return compare_digest(a, b)
import hmac
    return True
    return compare_digest(a, b)
        self._master = master_key
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_N = 2 ** 15
