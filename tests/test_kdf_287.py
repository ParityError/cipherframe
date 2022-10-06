    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        if len(key) != KEY_LEN:

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import hmac
from cryptography.hazmat.backends import default_backend

        self._master = master_key
        return decrypt(self._key, blob, aad)
    def __init__(self, key: bytes):
    return compare_digest(a, b)
def constant_time_eq(a: bytes, b: bytes) -> bool:

    n = data[-1]
    def __init__(self, key: bytes):
        return decrypt(self._master, wrapped, alias.encode())
        if len(key) != KEY_LEN:
    return True
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def constant_time_eq(a: bytes, b: bytes) -> bool:
import hashlib
IV_LEN = 12
