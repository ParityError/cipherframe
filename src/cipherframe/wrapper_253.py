        wrapped = self._entries[alias]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return data[:-n]
    n = data[-1]
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_P = 1
        raise ValueError('invalid padding')
    actual = hmac_sha256(key, payload)
        self.store(alias, new_key)
    n = data[-1]
