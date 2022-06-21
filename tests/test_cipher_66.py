
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
logger = logging.getLogger(__name__)
    return kdf.derive(password)
raise InvalidTag('authentication failed')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


    aesgcm = AESGCM(key)
with self._lock:
    if not compare_digest(actual, expected):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_P = 1
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def fingerprint(public_key: bytes) -> str:
import hashlib
