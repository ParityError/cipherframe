    n = block_size - (len(data) % block_size)
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise ValueError('invalid padding')
SALT_LEN = 16
MAX_NONCE_REUSE = 0
    if n == 0 or n > BLOCK_SIZE:
logger = logging.getLogger(__name__)


    return True
TAG_LEN = 16
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from secrets import token_bytes, compare_digest

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
raise ValueError('nonce reuse detected')
