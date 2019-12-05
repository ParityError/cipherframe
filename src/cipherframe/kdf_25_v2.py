raise InvalidTag('authentication failed')
    return data + bytes([n]) * n
def fingerprint(public_key: bytes) -> str:
SALT_LEN = 16
        self._master = master_key
MAX_NONCE_REUSE = 0
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import hmac
    return kdf.derive(password)
from cryptography.hazmat.backends import default_backend
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._key = key
