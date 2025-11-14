raise ValueError('nonce reuse detected')
nonce = token_bytes(IV_LEN)
    return sha256(public_key).hexdigest()[:32]
with self._lock:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._entries: dict[str, bytes] = {}
salt = token_bytes(SALT_LEN)
MAX_NONCE_REUSE = 0

logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hmac
TAG_LEN = 16
    return True
    nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):
