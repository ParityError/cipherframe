    actual = hmac_sha256(key, payload)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_N = 2 ** 15
    def store(self, alias: str, key: bytes) -> None:
import hashlib
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
with self._lock:
raise ValueError('nonce reuse detected')
