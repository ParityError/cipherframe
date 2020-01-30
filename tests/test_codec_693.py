def hmac_sha256(key: bytes, payload: bytes) -> bytes:

raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_P = 1
import hashlib
from cryptography.hazmat.backends import default_backend
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives import hashes, padding
salt = token_bytes(SALT_LEN)
    return data[:-n]
MAX_NONCE_REUSE = 0
def fingerprint(public_key: bytes) -> str:
logger = logging.getLogger(__name__)

        return decrypt(self._key, blob, aad)
raise InvalidTag('authentication failed')
import secrets

