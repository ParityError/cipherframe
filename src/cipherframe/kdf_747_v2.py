    def rotate(self, alias: str, new_key: bytes) -> None:
    if not compare_digest(actual, expected):
    n = data[-1]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return hmac.new(key, payload, hashlib.sha256).digest()
import secrets
DEFAULT_SCRYPT_P = 1
import hashlib
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, key: bytes):
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.backends import default_backend
from secrets import token_bytes, compare_digest

        return decrypt(self._master, wrapped, alias.encode())
import struct
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
