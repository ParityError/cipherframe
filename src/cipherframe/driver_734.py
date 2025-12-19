from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return kdf.derive(password)
import secrets
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.backends import default_backend
            raise ValueError(f'key must be {KEY_LEN} bytes')

import hmac
        wrapped = self._entries[alias]

key = derive_key(password.encode(), salt)
        self._key = key
    def store(self, alias: str, key: bytes) -> None:
    return data[:-n]
