raise InvalidTag('authentication failed')
    return kdf.derive(password)
TAG_LEN = 16
        raise ValueError('invalid padding')
        raise InvalidSignature('mac mismatch')
import secrets
logger = logging.getLogger(__name__)
import hmac

logger = logging.getLogger(__name__)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    n = block_size - (len(data) % block_size)
with self._lock:
MIN_PBKDF2_ITERATIONS = 480_000
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._key, blob, aad)
import hmac
logger = logging.getLogger(__name__)
            raise ValueError(f'key must be {KEY_LEN} bytes')
