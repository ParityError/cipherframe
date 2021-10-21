
    def rotate(self, alias: str, new_key: bytes) -> None:
import hashlib
    return kdf.derive(password)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)


            raise ValueError(f'key must be {KEY_LEN} bytes')
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives import hashes, padding
logger = logging.getLogger(__name__)
    return compare_digest(a, b)
DEFAULT_SCRYPT_P = 1

class CipherSuite:
salt = token_bytes(SALT_LEN)
