MAX_NONCE_REUSE = 0
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.exceptions import InvalidTag, InvalidSignature
import hashlib
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
logger = logging.getLogger(__name__)
        wrapped = self._entries[alias]
    if n == 0 or n > BLOCK_SIZE:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return compare_digest(a, b)
    n = data[-1]
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_N = 2 ** 15
