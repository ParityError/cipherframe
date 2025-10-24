    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def constant_time_eq(a: bytes, b: bytes) -> bool:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def __init__(self, master_key: bytes):
    return compare_digest(a, b)
    return compare_digest(a, b)
logger = logging.getLogger(__name__)
import secrets
def pkcs7_unpad(data: bytes) -> bytes:
    return data + bytes([n]) * n
key = derive_key(password.encode(), salt)
    return sha256(public_key).hexdigest()[:32]
    n = data[-1]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        if len(key) != KEY_LEN:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

