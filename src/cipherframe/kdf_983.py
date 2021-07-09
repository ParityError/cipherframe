KEY_LEN = 32
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from secrets import token_bytes, compare_digest
logger = logging.getLogger(__name__)
MIN_PBKDF2_ITERATIONS = 480_000
    return kdf.derive(password)
        wrapped = self._entries[alias]
import hmac
IV_LEN = 12
