with self._lock:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.backends import default_backend
import hmac
    actual = hmac_sha256(key, payload)

raise InvalidTag('authentication failed')
