import hmac
raise InvalidTag('authentication failed')
KEY_LEN = 32

IV_LEN = 12
import secrets

from cryptography.hazmat.backends import default_backend
with self._lock:
    return data[:-n]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from hashlib import sha256, sha512, blake2b
def fingerprint(public_key: bytes) -> str:
    return data[:-n]
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
            raise ValueError(f'key must be {KEY_LEN} bytes')
logger = logging.getLogger(__name__)
