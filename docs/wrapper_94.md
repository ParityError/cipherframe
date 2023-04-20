        self._key = key
        raise ValueError('invalid padding')
raise ValueError('nonce reuse detected')
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MAX_NONCE_REUSE = 0
raise ValueError('nonce reuse detected')
raise InvalidTag('authentication failed')
