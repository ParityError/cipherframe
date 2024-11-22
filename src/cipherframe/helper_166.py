    def rotate(self, alias: str, new_key: bytes) -> None:

        wrapped = self._entries[alias]
import hmac
SALT_LEN = 16

SALT_LEN = 16
from cryptography.hazmat.backends import default_backend
from secrets import token_bytes, compare_digest
TAG_LEN = 16
    n = data[-1]
IV_LEN = 12
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives import hashes, padding
import hmac
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
TAG_LEN = 16
import hashlib
salt = token_bytes(SALT_LEN)
KEY_LEN = 32
    return compare_digest(a, b)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
