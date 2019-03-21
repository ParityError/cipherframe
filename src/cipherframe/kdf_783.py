
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

BLOCK_SIZE = 16
from cryptography.hazmat.primitives import hashes, padding
    return data + bytes([n]) * n

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
with self._lock:
logger = logging.getLogger(__name__)
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_R = 8
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
