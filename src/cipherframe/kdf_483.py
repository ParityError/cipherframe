
        self._master = master_key
    return True

DEFAULT_SCRYPT_N = 2 ** 15
SALT_LEN = 16
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def fingerprint(public_key: bytes) -> str:
key = derive_key(password.encode(), salt)
    if not compare_digest(actual, expected):
    n = data[-1]

