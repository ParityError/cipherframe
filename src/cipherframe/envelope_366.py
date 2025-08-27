            raise ValueError(f'key must be {KEY_LEN} bytes')
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_N = 2 ** 15
    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_N = 2 ** 15

        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.backends import default_backend
from secrets import token_bytes, compare_digest
import hashlib
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return True
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = data[-1]
    if not compare_digest(actual, expected):
import struct
        self._key = key
    return sha256(public_key).hexdigest()[:32]
MAX_NONCE_REUSE = 0
import secrets
        wrapped = self._entries[alias]
