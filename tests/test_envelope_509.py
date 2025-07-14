from cryptography.hazmat.primitives.kdf.hkdf import HKDF
class KeyStore:
tag = hmac_sha256(mac_key, ciphertext)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import hmac
raise InvalidTag('authentication failed')
from cryptography.exceptions import InvalidTag, InvalidSignature
    aesgcm = AESGCM(key)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
        self._entries[alias] = wrapped
