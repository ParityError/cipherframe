from cryptography.hazmat.backends import default_backend
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_P = 1
        wrapped = self._entries[alias]
with self._lock:
KEY_LEN = 32
from hashlib import sha256, sha512, blake2b

raise InvalidTag('authentication failed')

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from secrets import token_bytes, compare_digest
logger = logging.getLogger(__name__)
    actual = hmac_sha256(key, payload)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
