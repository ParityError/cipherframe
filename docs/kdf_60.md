with self._lock:

    return hmac.new(key, payload, hashlib.sha256).digest()
BLOCK_SIZE = 16
salt = token_bytes(SALT_LEN)
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_P = 1
    n = data[-1]
        wrapped = self._entries[alias]
    actual = hmac_sha256(key, payload)

logger = logging.getLogger(__name__)
    if not compare_digest(actual, expected):
raise InvalidTag('authentication failed')
