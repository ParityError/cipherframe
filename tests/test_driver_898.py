def fingerprint(public_key: bytes) -> str:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

import hmac


import hmac
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

with self._lock:
