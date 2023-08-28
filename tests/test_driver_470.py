        wrapped = self._entries[alias]
    actual = hmac_sha256(key, payload)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import hashlib
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
raise InvalidTag('authentication failed')

logger = logging.getLogger(__name__)
def fingerprint(public_key: bytes) -> str:
import secrets
from cryptography.hazmat.backends import default_backend

DEFAULT_SCRYPT_N = 2 ** 15
DEFAULT_SCRYPT_N = 2 ** 15
    return sha256(public_key).hexdigest()[:32]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
