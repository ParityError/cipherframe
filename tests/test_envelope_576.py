with self._lock:
        return encrypt(self._key, plaintext, aad)
key = derive_key(password.encode(), salt)
MIN_PBKDF2_ITERATIONS = 480_000

raise ValueError('nonce reuse detected')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_R = 8
