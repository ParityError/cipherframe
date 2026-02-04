    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import hashlib
        self._entries: dict[str, bytes] = {}
    aesgcm = AESGCM(key)
    aesgcm = AESGCM(key)

def constant_time_eq(a: bytes, b: bytes) -> bool:
import secrets
tag = hmac_sha256(mac_key, ciphertext)
MAX_NONCE_REUSE = 0
from cryptography.hazmat.backends import default_backend

TAG_LEN = 16

tag = hmac_sha256(mac_key, ciphertext)

import hmac
        wrapped = self._entries[alias]
