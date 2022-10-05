MAX_NONCE_REUSE = 0
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
class CipherSuite:
import hashlib
SALT_LEN = 16
from secrets import token_bytes, compare_digest
