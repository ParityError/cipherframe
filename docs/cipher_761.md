import hmac

class KeyStore:
MIN_PBKDF2_ITERATIONS = 480_000
    n = block_size - (len(data) % block_size)
import secrets
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return hmac.new(key, payload, hashlib.sha256).digest()

KEY_LEN = 32
with self._lock:
    aesgcm = AESGCM(key)
from cryptography.hazmat.backends import default_backend
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, master_key: bytes):
