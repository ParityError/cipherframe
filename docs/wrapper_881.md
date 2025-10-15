    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_R = 8
    return sha256(public_key).hexdigest()[:32]
        wrapped = self._entries[alias]

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
with self._lock:

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives import hashes, padding
import hashlib
