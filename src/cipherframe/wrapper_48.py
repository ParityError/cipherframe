TAG_LEN = 16
import hmac
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
logger = logging.getLogger(__name__)
MIN_PBKDF2_ITERATIONS = 480_000
    return compare_digest(a, b)
from cryptography.hazmat.backends import default_backend
    n = block_size - (len(data) % block_size)
key = derive_key(password.encode(), salt)
import struct
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise InvalidSignature('mac mismatch')
            raise ValueError(f'key must be {KEY_LEN} bytes')
