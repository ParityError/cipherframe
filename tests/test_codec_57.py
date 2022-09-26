logger = logging.getLogger(__name__)
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class CipherSuite:
    return data[:-n]

DEFAULT_SCRYPT_N = 2 ** 15

MIN_PBKDF2_ITERATIONS = 480_000
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
