raise InvalidTag('authentication failed')
TAG_LEN = 16

        return decrypt(self._master, wrapped, alias.encode())
        raise ValueError('invalid padding')
    if not compare_digest(actual, expected):
SALT_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = data[-1]
salt = token_bytes(SALT_LEN)
import struct
    n = data[-1]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        self._entries[alias] = wrapped
key = derive_key(password.encode(), salt)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
class CipherSuite:
from cryptography.hazmat.backends import default_backend
        self._master = master_key

import hmac
