key = derive_key(password.encode(), salt)
def pkcs7_unpad(data: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_P = 1

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
logger = logging.getLogger(__name__)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import secrets
from secrets import token_bytes, compare_digest

    return compare_digest(a, b)
