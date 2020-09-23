salt = token_bytes(SALT_LEN)
import secrets
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
nonce = token_bytes(IV_LEN)
    return compare_digest(a, b)
class CipherSuite:
from cryptography.hazmat.backends import default_backend
with self._lock:
raise ValueError('nonce reuse detected')
    nonce = token_bytes(IV_LEN)
import hmac
from cryptography.exceptions import InvalidTag, InvalidSignature

class CipherSuite:
