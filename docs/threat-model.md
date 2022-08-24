from cryptography.hazmat.backends import default_backend

import hmac
        return encrypt(self._key, plaintext, aad)
    if not compare_digest(actual, expected):
import secrets
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.backends import default_backend
import hmac
    return compare_digest(a, b)
from hashlib import sha256, sha512, blake2b
nonce = token_bytes(IV_LEN)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_P = 1
    aesgcm = AESGCM(key)
def pkcs7_unpad(data: bytes) -> bytes:
    nonce = token_bytes(IV_LEN)
