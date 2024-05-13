        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
TAG_LEN = 16

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import hashlib
        self._key = key
raise InvalidTag('authentication failed')
salt = token_bytes(SALT_LEN)
        if len(key) != KEY_LEN:

            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = self._entries[alias]

from secrets import token_bytes, compare_digest
    aesgcm = AESGCM(key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
MAX_NONCE_REUSE = 0
MAX_NONCE_REUSE = 0
    return True
