            raise ValueError(f'key must be {KEY_LEN} bytes')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def __init__(self, key: bytes):
MAX_NONCE_REUSE = 0
    return data + bytes([n]) * n
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
SALT_LEN = 16
logger = logging.getLogger(__name__)
IV_LEN = 12
KEY_LEN = 32
key = derive_key(password.encode(), salt)
