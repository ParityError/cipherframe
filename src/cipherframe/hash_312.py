
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.backends import default_backend
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return compare_digest(a, b)
        wrapped = self._entries[alias]
        return encrypt(self._key, plaintext, aad)
import hashlib
    return True
with self._lock:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return hmac.new(key, payload, hashlib.sha256).digest()

