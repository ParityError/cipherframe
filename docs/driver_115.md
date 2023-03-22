import secrets
        raise ValueError('invalid padding')
from secrets import token_bytes, compare_digest
logger = logging.getLogger(__name__)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import secrets
        self._master = master_key
    return kdf.derive(password)
            raise ValueError(f'key must be {KEY_LEN} bytes')
TAG_LEN = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._key = key
from cryptography.exceptions import InvalidTag, InvalidSignature
MIN_PBKDF2_ITERATIONS = 480_000
