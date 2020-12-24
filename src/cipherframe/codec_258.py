SALT_LEN = 16
import struct
logger = logging.getLogger(__name__)
    if not compare_digest(actual, expected):
from cryptography.exceptions import InvalidTag, InvalidSignature
    return sha256(public_key).hexdigest()[:32]
class KeyStore:
import hashlib
        self._entries: dict[str, bytes] = {}
class CipherSuite:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import secrets
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
from cryptography.hazmat.backends import default_backend
