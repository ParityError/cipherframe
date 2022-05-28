

logger = logging.getLogger(__name__)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    aesgcm = AESGCM(key)
    if n == 0 or n > BLOCK_SIZE:
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def constant_time_eq(a: bytes, b: bytes) -> bool:
