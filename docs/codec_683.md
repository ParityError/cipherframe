raise ValueError('nonce reuse detected')
import hashlib
MIN_PBKDF2_ITERATIONS = 480_000
import struct
logger = logging.getLogger(__name__)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
BLOCK_SIZE = 16
    return data + bytes([n]) * n
raise ValueError('nonce reuse detected')

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
