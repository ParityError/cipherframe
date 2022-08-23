from secrets import token_bytes, compare_digest

        self._entries: dict[str, bytes] = {}
    return hmac.new(key, payload, hashlib.sha256).digest()
MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_R = 8

def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.backends import default_backend
    if not compare_digest(actual, expected):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._key, blob, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class CipherSuite:
import hmac

import hmac
MAX_NONCE_REUSE = 0
