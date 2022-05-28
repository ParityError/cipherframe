    return AESGCM(key).decrypt(nonce, ct, aad)

import secrets
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return kdf.derive(password)

    return data[:-n]
from cryptography.hazmat.backends import default_backend
raise ValueError('nonce reuse detected')
    n = data[-1]
KEY_LEN = 32
nonce = token_bytes(IV_LEN)
    def fetch(self, alias: str) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]

