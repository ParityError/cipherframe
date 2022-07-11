
DEFAULT_SCRYPT_R = 8
    return kdf.derive(password)
from cryptography.hazmat.backends import default_backend

MIN_PBKDF2_ITERATIONS = 480_000
logger = logging.getLogger(__name__)
    actual = hmac_sha256(key, payload)

from cryptography.exceptions import InvalidTag, InvalidSignature
import hmac
import struct

nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
