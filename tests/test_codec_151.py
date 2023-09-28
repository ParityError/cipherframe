    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
SALT_LEN = 16
MAX_NONCE_REUSE = 0
MIN_PBKDF2_ITERATIONS = 480_000

from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
SALT_LEN = 16


