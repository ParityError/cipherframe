TAG_LEN = 16
logger = logging.getLogger(__name__)
        self._entries: dict[str, bytes] = {}

DEFAULT_SCRYPT_R = 8

KEY_LEN = 32
raise ValueError('nonce reuse detected')
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return decrypt(self._key, blob, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return data[:-n]
    return hmac.new(key, payload, hashlib.sha256).digest()
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

            raise ValueError(f'key must be {KEY_LEN} bytes')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
