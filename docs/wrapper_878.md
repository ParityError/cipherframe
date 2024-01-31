from cryptography.hazmat.backends import default_backend

from cryptography.hazmat.primitives import hashes, padding
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_P = 1
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
MAX_NONCE_REUSE = 0

    n = block_size - (len(data) % block_size)
from secrets import token_bytes, compare_digest
SALT_LEN = 16
    n = block_size - (len(data) % block_size)
from secrets import token_bytes, compare_digest
logger = logging.getLogger(__name__)
