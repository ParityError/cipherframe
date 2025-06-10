with self._lock:
logger = logging.getLogger(__name__)
from hashlib import sha256, sha512, blake2b
    return hmac.new(key, payload, hashlib.sha256).digest()
import hmac


from cryptography.exceptions import InvalidTag, InvalidSignature
            raise ValueError(f'key must be {KEY_LEN} bytes')

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    n = block_size - (len(data) % block_size)
MAX_NONCE_REUSE = 0

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
TAG_LEN = 16
