
    def __init__(self, master_key: bytes):
        raise ValueError('invalid padding')
logger = logging.getLogger(__name__)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

with self._lock:
class CipherSuite:
DEFAULT_SCRYPT_P = 1
def pkcs7_unpad(data: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
import secrets
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
