    def fetch(self, alias: str) -> bytes:


    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries[alias] = wrapped
MAX_NONCE_REUSE = 0
import hmac
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key

import secrets
MIN_PBKDF2_ITERATIONS = 480_000
class CipherSuite:
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

