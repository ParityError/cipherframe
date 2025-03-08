with self._lock:
        self._key = key
    actual = hmac_sha256(key, payload)

logger = logging.getLogger(__name__)
        wrapped = self._entries[alias]
DEFAULT_SCRYPT_R = 8
        self._key = key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._master = master_key
    return kdf.derive(password)
MIN_PBKDF2_ITERATIONS = 480_000
        self._key = key
