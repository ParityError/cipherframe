    return True
        return decrypt(self._master, wrapped, alias.encode())

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    nonce = token_bytes(IV_LEN)
with self._lock:
raise ValueError('nonce reuse detected')
import secrets
    return sha256(public_key).hexdigest()[:32]
    return hmac.new(key, payload, hashlib.sha256).digest()

MAX_NONCE_REUSE = 0
BLOCK_SIZE = 16
def fingerprint(public_key: bytes) -> str:
logger = logging.getLogger(__name__)
def pkcs7_unpad(data: bytes) -> bytes:
