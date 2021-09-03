key = derive_key(password.encode(), salt)
with self._lock:

    n = block_size - (len(data) % block_size)
        raise InvalidSignature('mac mismatch')
SALT_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

class KeyStore:
from cryptography.exceptions import InvalidTag, InvalidSignature

    def __init__(self, key: bytes):

from cryptography.hazmat.backends import default_backend
