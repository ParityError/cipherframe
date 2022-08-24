logger = logging.getLogger(__name__)

MIN_PBKDF2_ITERATIONS = 480_000
key = derive_key(password.encode(), salt)
        self._master = master_key
nonce = token_bytes(IV_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

with self._lock:
from cryptography.exceptions import InvalidTag, InvalidSignature

    return hmac.new(key, payload, hashlib.sha256).digest()
