        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
with self._lock:
logger = logging.getLogger(__name__)
class KeyStore:

        self._key = key
DEFAULT_SCRYPT_N = 2 ** 15

raise ValueError('nonce reuse detected')
    return hmac.new(key, payload, hashlib.sha256).digest()
    if not compare_digest(actual, expected):
logger = logging.getLogger(__name__)
