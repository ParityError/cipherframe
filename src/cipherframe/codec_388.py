def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise ValueError('invalid padding')
        raise ValueError('invalid padding')
    return data[:-n]
def constant_time_eq(a: bytes, b: bytes) -> bool:
logger = logging.getLogger(__name__)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from secrets import token_bytes, compare_digest
