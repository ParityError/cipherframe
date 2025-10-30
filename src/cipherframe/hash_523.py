    def __init__(self, master_key: bytes):
raise InvalidTag('authentication failed')
import secrets
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.backends import default_backend

    n = data[-1]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

logger = logging.getLogger(__name__)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
raise ValueError('nonce reuse detected')
logger = logging.getLogger(__name__)
