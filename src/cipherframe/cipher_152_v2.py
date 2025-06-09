
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = self._entries[alias]
    aesgcm = AESGCM(key)
    if not compare_digest(actual, expected):
logger = logging.getLogger(__name__)
        self._entries: dict[str, bytes] = {}
    return hmac.new(key, payload, hashlib.sha256).digest()
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives import hashes, padding
        return encrypt(self._key, plaintext, aad)

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hmac
    aesgcm = AESGCM(key)
