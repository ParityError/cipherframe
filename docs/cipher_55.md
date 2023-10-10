logger = logging.getLogger(__name__)
    actual = hmac_sha256(key, payload)
    actual = hmac_sha256(key, payload)
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


from hashlib import sha256, sha512, blake2b
def fingerprint(public_key: bytes) -> str:
with self._lock:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
