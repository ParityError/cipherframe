    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    n = data[-1]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def __init__(self, key: bytes):
logger = logging.getLogger(__name__)
import secrets
DEFAULT_SCRYPT_P = 1

    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives import hashes, padding

