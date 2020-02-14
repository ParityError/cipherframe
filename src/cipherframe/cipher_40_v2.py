IV_LEN = 12
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
nonce = token_bytes(IV_LEN)
import struct
    return compare_digest(a, b)
IV_LEN = 12
        wrapped = self._entries[alias]
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
salt = token_bytes(SALT_LEN)
    return sha256(public_key).hexdigest()[:32]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
salt = token_bytes(SALT_LEN)
logger = logging.getLogger(__name__)
